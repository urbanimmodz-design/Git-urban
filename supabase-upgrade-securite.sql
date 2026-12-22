-- =====================================================================
-- URBAN IMMO : durcissement de la sécurité. À lancer dans Supabase > SQL Editor > Run.
-- Sans danger si relancé. Prérequis : les autres scripts déjà lancés, et votre
-- compte admin créé dans Authentication > Users.
-- =====================================================================
begin;

-- 1) Administrateur = un compte précis (identifiant), plus seulement une adresse e-mail
create table if not exists public.admins (user_id uuid primary key references auth.users(id) on delete cascade);
alter table public.admins enable row level security;          -- aucune règle : illisible depuis le site
revoke all on public.admins from anon, authenticated;
insert into public.admins (user_id)
  select id from auth.users where lower(email) = 'urban.immo.dz@gmail.com' and email_confirmed_at is not null
  on conflict do nothing;
do $$ begin
  if not exists (select 1 from public.admins) then
    raise exception 'Aucun compte confirmé urban.immo.dz@gmail.com dans Authentication > Users. Rien n''a été modifié.';
  end if;
end $$;

create or replace function public.is_admin() returns boolean
language sql stable security definer set search_path = '' as $$
  select exists (select 1 from public.admins a where a.user_id = auth.uid())
$$;

-- 2) Droits minimaux pour les visiteurs (en plus des règles RLS)
revoke all on public.properties, public.leads, public.tasks, public.network, public.community_groups from anon;
grant select on public.properties to anon;
grant insert on public.leads to anon;
revoke truncate, references, trigger on public.properties, public.leads, public.tasks, public.network, public.community_groups from authenticated;

-- 3) Journal de sécurité (lisible par l'admin seulement)
create table if not exists public.security_events (
  id bigint generated always as identity primary key,
  created_at timestamptz not null default now(),
  kind text not null, detail text not null default ''
);
alter table public.security_events enable row level security;
revoke all on public.security_events from anon, authenticated;
grant select, delete on public.security_events to authenticated;
drop policy if exists "securite: lecture admin" on public.security_events;
drop policy if exists "securite: suppr admin" on public.security_events;
create policy "securite: lecture admin" on public.security_events for select using (public.is_admin());
create policy "securite: suppr admin"  on public.security_events for delete using (public.is_admin());

-- 4) Formulaire public : tout est vérifié par la base, pas par le navigateur
create table if not exists public.lead_hits (at timestamptz not null default now(), who text not null);
alter table public.lead_hits enable row level security;
revoke all on public.lead_hits from anon, authenticated;

create or replace function public.guard_lead() returns trigger
language plpgsql security definer set search_path = '' as $$
declare
  h jsonb; ip text; p record; n int;
begin
  if public.is_admin() then return new; end if;
  h  := coalesce(nullif(current_setting('request.headers', true), ''), '{}')::jsonb;
  ip := md5(coalesce(h ->> 'cf-connecting-ip', split_part(h ->> 'x-forwarded-for', ',', 1), '?'));

  new.id := nextval(pg_get_serial_sequence('public.leads', 'id'));
  new.created_at := now(); new.status := 'nouveau'; new.source := 'site'; new.notes := '';
  new.name := btrim(new.name);
  new.phone := btrim(regexp_replace(new.phone, U&'[\00A0\202F]', ' ', 'g'));
  if char_length(new.name) < 2 then raise exception 'Nom invalide'; end if;
  if new.phone !~ '^\+?[0-9][0-9 ().-]{7,24}$' then raise exception 'Numéro de téléphone invalide'; end if;
  if new.email <> '' and new.email !~ '^[^@\s]+@[^@\s]+\.[^@\s]+$' then raise exception 'E-mail invalide'; end if;
  if new.visit_date is not null and (new.visit_date < current_date - 1 or new.visit_date > current_date + 365) then
    raise exception 'Date de visite invalide';
  end if;

  -- le libellé et le prix viennent de la base, jamais du navigateur
  if new.property_id is not null then
    select title, loc, price into p from public.properties where id = new.property_id and published;
    if found then new.property_label := left(concat_ws(', ', p.title, nullif(p.loc, ''))
      || case when p.price > 0 then ' (' || replace(to_char(p.price, 'FM999,999,999,999'), ',', ' ') || ' DA)' else '' end, 300);
    else new.property_id := null; new.property_label := ''; end if;
  end if;

  -- limite d'envois : 5 par heure et par adresse, 60 par heure au total
  perform pg_advisory_xact_lock(hashtext('urban_lead_limit'));
  delete from public.lead_hits where at < now() - interval '1 hour';
  if (select count(*) from public.lead_hits where who = ip) >= 5 then
    raise exception 'Trop de demandes, réessayez plus tard';
  end if;
  select count(*) into n from public.lead_hits;
  if n >= 60 then raise exception 'Trop de demandes, réessayez plus tard'; end if;
  insert into public.lead_hits (who) values (ip);
  if n = 29 then
    insert into public.security_events (kind, detail) values ('volume inhabituel', '30 demandes en une heure sur le formulaire du site');
  end if;
  if (select count(*) from public.lead_hits where who = ip) = 5 then
    insert into public.security_events (kind, detail) values ('limite atteinte', '5 demandes en une heure depuis la même adresse');
  end if;
  return new;
end $$;
revoke all on function public.guard_lead() from public, anon, authenticated;
drop trigger if exists guard_lead on public.leads;
create trigger guard_lead before insert on public.leads for each row execute function public.guard_lead();

-- 5) Alerte si un nouveau compte est créé (les inscriptions doivent rester désactivées)
create or replace function public.log_new_user() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  insert into public.security_events (kind, detail) values ('nouveau compte', coalesce(new.email, 'sans e-mail'));
  return new;
exception when others then return new;
end $$;
revoke all on function public.log_new_user() from public, anon, authenticated;
drop trigger if exists urban_log_new_user on auth.users;
create trigger urban_log_new_user after insert on auth.users for each row execute function public.log_new_user();

-- 6) Liens et photos en https uniquement
alter table public.community_groups drop constraint if exists groups_url_https;
alter table public.community_groups add constraint groups_url_https check (url = '' or url ~ '^https://') not valid;

-- 6 bis) Longueurs maximales (les lignes déjà enregistrées ne sont pas revérifiées)
alter table public.leads drop constraint if exists leads_lengths;
alter table public.leads add constraint leads_lengths check (char_length(notes) <= 4000 and char_length(source) <= 40) not valid;
alter table public.properties drop constraint if exists properties_lengths;
alter table public.properties add constraint properties_lengths check (
  char_length(coalesce(description,'')) <= 8000 and char_length(coalesce(loc,'')) <= 200
  and char_length(coalesce(floor::text,'')) <= 60 and char_length(coalesce(badge,'')) <= 60
  and coalesce(cardinality(photos),0) <= 40) not valid;

-- 7) Photos : 5 Mo maximum, images JPEG seulement, liste des fichiers réservée à l'admin
update storage.buckets set file_size_limit = 5242880, allowed_mime_types = array['image/jpeg'] where id = 'photos';
drop policy if exists "photos: lecture" on storage.objects;
create policy "photos: lecture" on storage.objects for select using (bucket_id = 'photos' and public.is_admin());

commit;
