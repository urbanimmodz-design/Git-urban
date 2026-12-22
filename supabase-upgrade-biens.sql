-- Urban Immo : mise à jour des biens (types, typologie, vente/location, état, documents, conditions)
-- À lancer UNE SEULE FOIS dans Supabase > SQL Editor > Run. Sans danger si vous le relancez.
-- Vos biens existants sont conservés (ils passent en « Vente »).

alter table public.properties drop constraint if exists properties_type_check;
alter table public.properties add constraint properties_type_check
  check (type in ('Appartement','Duplex','Villa','Niveau de villa','Immeuble','Local','Local commercial','Bureau','Dépôt / Hangar','Terrain','Ferme'));

alter table public.properties add column if not exists deal   text   not null default 'Vente';
alter table public.properties add column if not exists layout text   not null default '';
alter table public.properties add column if not exists cond   text   not null default '';
alter table public.properties add column if not exists docs   text[] not null default '{}';
alter table public.properties add column if not exists terms  text[] not null default '{}';

alter table public.properties drop constraint if exists properties_deal_check;
alter table public.properties add constraint properties_deal_check
  check (deal in ('Vente','Location','Location vacances'));

update public.properties set type='Local commercial' where type='Local';

alter table public.properties add column if not exists wilaya text not null default 'Alger';
