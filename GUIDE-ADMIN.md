# Guide : espace administrateur Urban Immo

Après ces étapes, vous aurez :
- une page **/admin.html** protégée par votre e-mail et votre mot de passe ;
- un **tableau de bord** (nouveaux contacts, rendez-vous à venir, biens publiés) ;
- un **CRM** : toutes les demandes de visite du site dans un tableau, avec statut, notes, appel et WhatsApp en un clic, export Excel (CSV) ;
- la **gestion des biens** : photos, prix, surface, pièces, avantages, publication, sans toucher au code.

Tout est gratuit (offre gratuite de Supabase). Comptez 15 minutes, une seule fois.

## Étape 1 : créer le projet Supabase
1. Allez sur https://supabase.com et créez un compte gratuit (avec votre e-mail Urban Immo).
2. Cliquez sur **New project**. Nom : `urban-immo`. Choisissez un mot de passe de base de données (gardez-le de côté) et la région la plus proche (par exemple Frankfurt ou Paris).
3. Attendez environ 2 minutes que le projet soit prêt.

## Étape 2 : créer les tables
1. Dans le menu de gauche, ouvrez **SQL Editor**, puis **New query**.
2. Ouvrez le fichier `supabase-setup.sql`, copiez tout son contenu, collez-le, puis cliquez sur **Run**.
3. Vous devez voir « Success ». Le fichier crée la table des biens, la table des contacts, le dossier des photos et les règles de sécurité.

Si votre e-mail administrateur n'est pas `urban.immo.dz@gmail.com`, changez-le dans le fichier SQL (fonction `is_admin`) **et** dans `config.js` avant de continuer.

## Étape 3 : relier le site
1. Dans Supabase, ouvrez **Project Settings** (roue dentée, ou menu ☰ sur téléphone), puis **API Keys**.
2. Copiez la clé **publique** :
   - onglet **Publishable and secret API keys** : la clé « Publishable » (commence par `sb_publishable_`) ;
   - ou onglet **Legacy anon, service_role API keys** : la clé **anon public** (commence par `eyJ`).
   Les deux fonctionnent. **Ne copiez jamais la clé « secret » ou « service_role ».**
3. L'adresse du projet (**Project URL**) se trouve dans **Project Settings**, puis **Data API** (c'est l'adresse qui commence par `https://` et finit par `.supabase.co`).
4. Ouvrez `config.js` et collez-les :
   ```js
   SUPABASE_URL: 'https://xxxxx.supabase.co',
   SUPABASE_ANON_KEY: 'sb_publishable_...  (ou eyJhbGciOi...)',
   ```
   Cette clé publique peut rester dans le site : la sécurité est assurée par les règles de la base.
5. Envoyez les fichiers sur GitHub (ou glissez le dossier sur Netlify).

## Étape 4 : créer votre compte administrateur
1. Dans Supabase : **Authentication**, puis **Users**, puis **Add user**, puis **Create new user**.
2. E-mail : `urban.immo.dz@gmail.com`, choisissez un mot de passe solide, cochez **Auto Confirm User**.
3. Toujours dans **Authentication**, ouvrez **Sign In / Providers** (ou **Settings**) et **désactivez « Allow new users to sign up »**. Ainsi personne d'autre ne peut créer de compte.

## Étape 5 : utiliser l'espace admin
1. Ouvrez `https://urban-immo.netlify.app/admin.html` et connectez-vous.
2. Onglet **Biens** : cliquez sur **Importer les exemples** pour partir des 8 modèles (ils sont importés en brouillon), ou sur **+ Ajouter un bien**. Remplissez les champs, cochez les avantages, ajoutez les photos, cochez **Publié sur le site**, puis **Enregistrer**. Le bien apparaît tout de suite sur le site.
3. Onglet **Contacts et rendez-vous** : chaque demande envoyée depuis le site arrive ici. Changez le statut (nouveau, contacté, RDV confirmé, visite faite, clos, perdu), ajoutez vos notes, appelez ou écrivez sur WhatsApp en un clic. Vous pouvez aussi ajouter un contact reçu par téléphone ou sur place.
4. Mettez l'adresse `/admin.html` dans les favoris de votre téléphone.

## Suivi du travail : tâches, carnet de contacts, groupes

Trois onglets s'ajoutent au tableau de bord :

- **Tâches** : marketing digital, vente, recherche de biens, administratif. Le bouton « Importer le plan de 30 jours » crée 29 tâches datées à partir d'aujourd'hui (sans doublon si vous le relancez). Cochez une tâche pour la terminer.
- **Carnet** : propriétaires, promoteurs, notaires, agences, apporteurs d'affaires. Chaque fiche a un statut, une date de relance, et des boutons Appeler et WhatsApp. « ✓ Contacté » enregistre la date du jour et programme une relance dans 3 jours.
- **Groupes** : groupes Facebook, WhatsApp, Instagram, TikTok, Telegram. Notez le lien, le nombre de membres, les règles, et « ✓ Publié » programme la prochaine publication.

Le tableau de bord affiche les tâches du jour, les contacts à relancer et les mandats signés.

**Si vous aviez déjà lancé `supabase-setup.sql` avant cette mise à jour** : ouvrez SQL Editor, collez le contenu de `supabase-upgrade-crm.sql`, cliquez sur **Run** (une seule fois, sans danger si vous le relancez), puis cliquez sur **Actualiser** dans l'espace admin.

## Types de biens et critères de recherche

Chaque bien se décrit maintenant avec :

- **Transaction** : vente, location, location vacances (le prix s'affiche « DA », « DA/mois » ou « DA/nuit »).
- **Type** : appartement, duplex, villa, niveau de villa, immeuble, local commercial, bureau, dépôt/hangar, terrain, ferme.
- **Typologie** : Studio, F1 à F5, F6+ (le nombre de pièces se remplit tout seul).
- **État** : neuf, bon état, à rénover, en construction, semi-fini.
- **Documents** : acte notarié, livret foncier, acte administratif, permis de construire, certificat de conformité, décision d'attribution. Ne cochez que ce que le propriétaire possède réellement.
- **Conditions** : prix négociable, facilités de paiement, crédit bancaire possible.
- **24 équipements** : ascenseur, balcon, terrasse, jardin, garage, cave, cuisine équipée, climatisation, chauffage, gaz de ville, meublé, gardien, clinique, mer, etc.

Sur le site, les visiteurs filtrent par tous ces critères, trient par prix ou surface, et un bouton « Envoyer ma recherche » vous transmet leur demande sur WhatsApp quand rien ne correspond.

**Si vous aviez déjà lancé `supabase-setup.sql` avant cette mise à jour** : lancez une seule fois `supabase-upgrade-biens.sql` dans SQL Editor (vos biens sont conservés, ils passent en « Vente »), puis cliquez sur **Actualiser** dans l'espace admin.

## Bon à savoir
- **Photos** : elles sont réduites automatiquement (1600 px) pour garder le site rapide. L'offre gratuite offre 1 Go de stockage, ce qui représente plusieurs milliers de photos.
- **Mot de passe oublié** : le bouton sur la page de connexion envoie un lien par e-mail. Il faut que l'adresse du site soit autorisée dans Supabase : **Authentication**, **URL Configuration**, **Site URL** = `https://urban-immo.netlify.app`.
- **Sans base de données** : si `config.js` est vide, le site affiche les biens du fichier `biens.js`, comme avant.
- **Projet en pause** : sur l'offre gratuite, Supabase met un projet en pause après environ 7 jours sans aucune activité. Ouvrez simplement l'espace admin de temps en temps, ou réactivez-le d'un clic dans le tableau de bord Supabase.
- **Sauvegarde** : le bouton **Exporter (CSV)** télécharge tous vos contacts, ouvrable dans Excel.
- **Données personnelles** : les demandes contiennent les noms et téléphones de vos clients. Gardez votre mot de passe pour vous.

## Sécurité

**Une fois : SQL Editor.** Lancez `supabase-upgrade-securite.sql` (après les autres scripts). Si vous relancez `supabase-setup.sql`, relancez ensuite ce fichier.

**Une fois : réglages Supabase (Authentication)**
1. Sign In / Providers : **désactivez « Allow new users to sign up »** ; laissez « Confirm email » activé.
2. Providers > Email : longueur minimale du mot de passe **12**, expiration du lien/code e-mail **900** secondes.
3. URL Configuration : Site URL `https://urbanimmodz-design.github.io/Git-urban/` ; Redirect URLs `https://urbanimmodz-design.github.io/Git-urban/admin.html`.
4. Rate Limits : gardez des limites basses.

**Comptes** : activez la double authentification sur GitHub, Supabase et votre boîte Gmail.

**Surveillance** : les alertes apparaissent sur le tableau de bord. Les connexions échouées sont dans Supabase > Logs > Auth.

**Si vous modifiez un script dans `index.html` ou `admin.html`** : lancez `python3 tools/build_ar.py`, sinon le navigateur bloquera le script (c'est la protection contre l'injection).
