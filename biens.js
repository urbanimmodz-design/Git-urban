/* =====================================================================
   URBAN IMMO — LISTE DES BIENS  (c'est le seul fichier à modifier)
   ---------------------------------------------------------------------
   Pour AJOUTER un bien : copiez un bloc { ... }, collez-le à la suite
   (sans oublier la virgule) et changez les valeurs.
   Pour SUPPRIMER un bien : effacez son bloc { ... }.

   Champs :
     id      numéro unique (1, 2, 3 ...)
     deal    'Vente' | 'Location' | 'Location vacances'   (défaut : Vente)
     type    'Appartement' | 'Duplex' | 'Villa' | 'Niveau de villa' | 'Immeuble'
             | 'Local commercial' | 'Bureau' | 'Dépôt / Hangar' | 'Terrain' | 'Ferme'
     layout  typologie : 'Studio' | 'F1' | 'F2' | 'F3' | 'F4' | 'F5' | 'F6+'
             (facultatif : déduite du nombre de pièces si absente)
     cond    état : 'Neuf' | 'Bon état' | 'À rénover' | 'En construction' | 'Semi-fini'
     docs    documents : 'Acte notarié', 'Livret foncier', 'Acte administratif',
             'Permis de construire', 'Certificat de conformité', 'Décision d’attribution'
     terms   conditions : 'Prix négociable', 'Facilités de paiement', 'Crédit bancaire possible'
     title   titre court de l'annonce
     loc     quartier / commune
     price   prix en DA, chiffres seulement (24500000)
     m2      surface en m²
     rooms   nombre de pièces (0 pour un terrain)
     floor   étage ou précision (ex. '3e étage', 'Rez-de-chaussée')
     am      commodités : tram, metro, mosquee, vue, calme, cloture,
             secure, commerces, ecoles, parking, ascenseur, balcon, terrasse,
             jardin, garage, cave, cuisine, clim, chauffage, gaz, meuble,
             gardien, hopital, mer
     text    description affichée dans « Voir le détail »
     photos  liste de photos, la 1re est la photo principale
             ex. photos:['photos/f4-salon.jpg','photos/f4-cuisine.jpg']
             (sans photo, un dessin est affiché)
     badge   facultatif : 'Nouveau', 'Prix réduit', 'Vendu' ...
     example true = affiche l'étiquette « Exemple » (à supprimer
             sur vos vrais biens)
   ===================================================================== */
var PROPS = [
  {example:true,id:1,deal:'Vente',type:'Appartement',layout:'F4',cond:'Bon état',docs:['Acte notarié','Livret foncier'],terms:['Prix négociable'],title:'F4 lumineux, vue dégagée',loc:'Bordj El Kifan, centre',price:24500000,m2:98,rooms:4,floor:'3e étage',am:['tram','mosquee','commerces','vue','balcon','cuisine'],text:'Séjour traversant, deux balcons, cuisine équipée. Tramway à pied, mosquée et marché dans la rue.'},
  {example:true,id:2,deal:'Location',type:'Appartement',layout:'F3',cond:'Bon état',terms:[],title:'F3 en résidence fermée',loc:'Bordj El Kifan',price:65000,m2:74,rooms:3,floor:'2e étage',am:['cloture','secure','calme','parking','gardien'],text:'Résidence clôturée avec gardiennage, parking, quartier calme. Idéal pour une famille.'},
  {example:true,id:3,deal:'Vente',type:'Villa',layout:'F6+',cond:'Bon état',docs:['Acte notarié','Livret foncier','Certificat de conformité'],terms:['Prix négociable','Crédit bancaire possible'],title:'Villa R+1 au calme',loc:'Bordj El Bahri',price:62000000,m2:220,rooms:6,floor:'Terrain 300 m²',am:['calme','vue','cloture','parking','jardin','garage'],text:'Villa avec jardin et garage, rue tranquille, vue dégagée. Clôture complète.'},
  {example:true,id:4,deal:'Vente',type:'Appartement',layout:'F2',cond:'Neuf',docs:['Acte notarié','Permis de construire'],terms:['Facilités de paiement','Crédit bancaire possible'],title:'F2 neuf près du tramway',loc:'Bab Ezzouar',price:14800000,m2:52,rooms:2,floor:'4e étage',am:['tram','commerces','ecoles','secure','ascenseur'],text:'Immeuble neuf, ascenseur, commerces et écoles autour. Pratique pour un premier achat.'},
  {example:true,id:5,deal:'Vente',type:'Duplex',layout:'F5',cond:'Bon état',docs:['Acte notarié','Livret foncier'],terms:['Prix négociable'],title:'F5 duplex familial',loc:'Dar El Beïda',price:41000000,m2:130,rooms:5,floor:'Duplex',am:['mosquee','ecoles','calme','secure','terrasse','chauffage'],text:'Duplex spacieux, quatre chambres, résidence sécurisée, mosquée et école à quelques minutes.'},
  {example:true,id:6,deal:'Vente',type:'Appartement',layout:'F3',cond:'À rénover',docs:['Acte notarié'],terms:['Prix négociable'],title:'F3 proche du métro',loc:'Hussein Dey',price:26000000,m2:80,rooms:3,floor:'1er étage',am:['metro','tram','commerces','mosquee','gaz'],text:'Métro et commerces à pied, immeuble bien entretenu, idéal pour travailler au centre.'},
  {example:true,id:7,deal:'Vente',type:'Terrain',cond:'',docs:['Acte notarié','Livret foncier'],terms:['Prix négociable'],title:'Terrain constructible',loc:'Rouïba',price:36000000,m2:400,rooms:0,floor:'Façade 16 m',am:['calme','vue'],text:'Terrain plat, viabilisé, accès facile. À construire selon vos plans.'},
  {example:true,id:8,deal:'Vente',type:'Local commercial',cond:'Bon état',docs:['Acte notarié'],terms:[],title:'Local commercial passant',loc:'Bordj El Kifan',price:21000000,m2:45,rooms:1,floor:'Rez-de-chaussée',am:['tram','commerces','parking'],text:'Vitrine sur rue passante, proche du tramway, à deux pas du marché.'},
  {example:true,id:9,deal:'Vente',type:'Niveau de villa',layout:'F3',cond:'Neuf',docs:['Acte administratif','Permis de construire'],terms:['Facilités de paiement'],title:'Niveau de villa indépendant',loc:'El Marsa',price:19500000,m2:110,rooms:3,floor:'1er niveau',am:['calme','terrasse','garage','mer'],text:'Niveau de villa avec entrée indépendante et terrasse, dans un quartier résidentiel calme.'},
  {example:true,id:10,deal:'Location',type:'Appartement',layout:'Studio',cond:'Bon état',terms:[],title:'Studio meublé, idéal étudiant ou jeune actif',loc:'Bab Ezzouar',price:38000,m2:32,rooms:1,floor:'5e étage',am:['meuble','ascenseur','tram','clim'],text:'Studio meublé et équipé, ascenseur, tramway à pied. Disponible rapidement.'}
];
