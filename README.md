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

## Version arabe
`ar.html` est générée automatiquement à partir de `index.html` (écriture de droite à gauche, textes traduits).
Après toute modification de `index.html`, relancez : `python3 tools/build_ar.py`.
Les biens saisis dans l'admin s'affichent tels que vous les écrivez : rédigez-les en arabe pour la version arabe.
