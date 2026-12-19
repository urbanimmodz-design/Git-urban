# Urban Immo — site web

Site d'une page pour Urban Immo (conseiller immobilier, Bordj El Kifan, Alger).

## Modifier les biens
- Les annonces sont dans `biens.js` (explications en français en haut du fichier).
- Les photos vont dans le dossier `photos/`.
- Ne pas modifier `index.html` sauf pour changer la mise en page.

## Mise en ligne
Hébergé sur Netlify. Chaque `git push` sur la branche `main` met le site à jour automatiquement.
Les demandes de visite arrivent via Netlify Forms (formulaire « visite ») et par WhatsApp.

## Espace administrateur
Voir `GUIDE-ADMIN.md` : tableau de bord, CRM (contacts et rendez-vous) et gestion des biens avec photos (page `admin.html`, base Supabase gratuite).
Fichiers : `admin.html`, `config.js`, `supabase-setup.sql`.
