/* =====================================================================
   URBAN IMMO — LISTE DES BIENS  (c'est le seul fichier à modifier)
   ---------------------------------------------------------------------
   Pour AJOUTER un bien : copiez un bloc { ... }, collez-le à la suite
   (sans oublier la virgule) et changez les valeurs.
   Pour SUPPRIMER un bien : effacez son bloc { ... }.

   Champs :
     id      numéro unique (1, 2, 3 ...)
     type    'Appartement' | 'Villa' | 'Terrain' | 'Local'
     title   titre court de l'annonce
     loc     quartier / commune
     price   prix en DA, chiffres seulement (24500000)
     m2      surface en m²
     rooms   nombre de pièces (0 pour un terrain)
     floor   étage ou précision (ex. '3e étage', 'Rez-de-chaussée')
     am      commodités : tram, metro, mosquee, vue, calme, cloture,
             secure, commerces, ecoles, parking
     text    description affichée dans « Voir le détail »
     photos  liste de photos, la 1re est la photo principale
             ex. photos:['photos/f4-salon.jpg','photos/f4-cuisine.jpg']
             (sans photo, un dessin est affiché)
     badge   facultatif : 'Nouveau', 'Prix réduit', 'Vendu' ...
     example true = affiche l'étiquette « Exemple » (à supprimer
             sur vos vrais biens)
   ===================================================================== */
const PROPS = [
  {example:true,id:1,type:'Appartement',title:'F4 lumineux, vue dégagée',loc:'Bordj El Kifan, centre',price:24500000,m2:98,rooms:4,floor:'3e étage',am:['tram','mosquee','commerces','vue'],text:'Séjour traversant, deux balcons, cuisine équipée. Tramway à pied, mosquée et marché dans la rue.'},
  {example:true,id:2,type:'Appartement',title:'F3 en résidence fermée',loc:'Bordj El Kifan',price:18900000,m2:74,rooms:3,floor:'2e étage',am:['cloture','secure','calme','parking'],text:'Résidence clôturée avec gardiennage, parking, quartier calme. Idéal pour une famille.'},
  {example:true,id:3,type:'Villa',title:'Villa R+1 au calme',loc:'Bordj El Bahri',price:62000000,m2:220,rooms:6,floor:'Terrain 300 m²',am:['calme','vue','cloture','parking'],text:'Villa avec jardin et garage, rue tranquille, vue dégagée. Clôture complète.'},
  {example:true,id:4,type:'Appartement',title:'F2 neuf près du tramway',loc:'Bab Ezzouar',price:14800000,m2:52,rooms:2,floor:'4e étage',am:['tram','commerces','ecoles','secure'],text:'Immeuble neuf, ascenseur, commerces et écoles autour. Pratique pour un premier achat.'},
  {example:true,id:5,type:'Appartement',title:'F5 duplex familial',loc:'Dar El Beïda',price:41000000,m2:130,rooms:5,floor:'Duplex',am:['mosquee','ecoles','calme','secure'],text:'Duplex spacieux, quatre chambres, résidence sécurisée, mosquée et école à quelques minutes.'},
  {example:true,id:6,type:'Appartement',title:'F3 proche du métro',loc:'Hussein Dey',price:26000000,m2:80,rooms:3,floor:'1er étage',am:['metro','tram','commerces','mosquee'],text:'Métro et commerces à pied, immeuble bien entretenu, idéal pour travailler au centre.'},
  {example:true,id:7,type:'Terrain',title:'Terrain constructible',loc:'Rouïba',price:36000000,m2:400,rooms:0,floor:'Façade 16 m',am:['calme','vue'],text:'Terrain plat, viabilisé, accès facile. À construire selon vos plans.'},
  {example:true,id:8,type:'Local',title:'Local commercial passant',loc:'Bordj El Kifan',price:21000000,m2:45,rooms:1,floor:'Rez-de-chaussée',am:['tram','commerces','parking'],text:'Vitrine sur rue passante, proche du tramway, à deux pas du marché.'}
];
