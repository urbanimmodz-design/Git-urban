#!/usr/bin/env python3
"""Génère ar.html (version arabe, RTL) à partir de index.html.
Usage : python3 tools/build_ar.py   (à relancer après chaque modification de index.html)"""
import re, sys, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
src = (root/'index.html').read_text(encoding='utf-8')
URL = 'https://urban-immo.netlify.app/'
miss = []

# ---------- 1) Textes HTML (texte entre balises) ----------
H = {
'Type de bien (plusieurs choix possibles)':'نوع العقار (يمكن اختيار عدة أنواع)','Wilaya (plusieurs choix possibles)':'الولاية (يمكن اختيار عدة ولايات)','Communes':'البلديات','Toutes les wilayas':'كل الولايات',
'Transaction':'نوع المعاملة','Budget minimum':'الميزانية الدنيا','Budget maximum':'الميزانية القصوى',
'Typologie (plusieurs choix possibles)':'نمط الشقة (يمكن اختيار عدة أنماط)','Plus de critères':'معايير إضافية','Surface minimale':'المساحة الدنيا',
'État du bien':'حالة العقار','Trier par':'الترتيب حسب','Documents du bien':'وثائق العقار','Conditions de vente':'شروط البيع',
'Vous ne trouvez pas votre bien ?':'لم تجدوا عقاركم؟','Envoyez votre recherche en un clic : je cherche pour vous et je vous réponds sur WhatsApp.':'أرسلوا طلب بحثكم بضغطة واحدة: أبحث لكم وأردّ عليكم عبر واتساب.','Envoyer ma recherche':'إرسال طلب بحثي',
'Menu':'القائمة','Les biens':'العقارات','Avantages':'المزايا','Mon accompagnement':'مرافقتي لكم',
'Réserver une visite':'احجز زيارة','Contact':'اتصل بنا','Conseiller immobilier · Alger':'مستشار عقاري · الجزائر العاصمة',
'Votre foyer,':'منزلكم،','votre avenir.':'مستقبلكم.',
'Parcourez les biens, comparez les quartiers et choisissez en confiance. Quand un bien vous plaît, réservez votre visite en deux minutes.':'تصفّحوا العقارات، قارنوا بين الأحياء واختاروا بثقة. وعندما يعجبكم عقار، احجزوا زيارتكم في دقيقتين.',
'Voir les biens':'شاهد العقارات','Type de bien':'نوع العقار',

'Autour du bien':'محيط العقار','Rechercher':'بحث','Défiler':'مرّر للأسفل','Catalogue':'الكتالوج',
'Choisissez le bien qui vous ressemble':'اختاروا العقار الذي يشبهكم',
'Filtrez par transaction, type (F2, F3, duplex, villa…), budget, surface, état, documents et par ce qui compte autour : transports, mosquée, calme, sécurité.':'صفّوا حسب المعاملة والنوع (F2، F3، دوبلكس، فيلا…) والميزانية والمساحة والحالة والوثائق وما يهمّكم في المحيط: النقل، المسجد، الهدوء، الأمان.',


'Effacer les filtres':'مسح التصفية','Les avantages de mes biens':'مزايا عقاراتي','Vivre bien, tout de suite':'عيشوا براحة من اليوم الأول',
'Chaque bien est choisi pour son quotidien : tout est à proximité, le quartier est calme et vous vous sentez en sécurité.':'كل عقار مختار من أجل الحياة اليومية: كل شيء قريب، والحي هادئ، وتشعرون بالأمان.',
'Pourquoi me confier votre projet':'لماذا تثقون بي في مشروعكم',
"Acheter est une grande décision. Je reste à vos côtés, de la première question jusqu'à la visite.":'الشراء قرار كبير. أبقى إلى جانبكم من أول سؤال حتى الزيارة.',
'Je cherche pour vous':'أبحث لكم','Dites-moi votre budget, votre quartier et vos critères. Je sélectionne les biens qui correspondent vraiment.':'أخبروني بميزانيتكم وحيّكم ومعاييركم، وأنتقي لكم العقارات المناسبة فعلاً.',
'Visites accompagnées':'زيارات مرافَقة','Je vous retrouve sur place, je vous montre le bien et le quartier, et je réponds à toutes vos questions.':'ألتقي بكم في عين المكان، أُريكم العقار والحي، وأجيب عن كل أسئلتكم.',
'Un seul interlocuteur':'محاور واحد','Vous parlez toujours à la même personne, par téléphone ou sur WhatsApp, sans intermédiaires.':'تتحدثون دائماً مع الشخص نفسه، هاتفياً أو عبر واتساب، دون وسطاء.',
'Biens en ligne':'عقارات متاحة','Quartiers':'أحياء',"M DA, prix d'entrée":'مليون دج، سعر الانطلاق',
'Comment ça marche':'كيف نعمل','De votre idée à la visite, en 4 étapes':'من فكرتكم إلى الزيارة في 4 خطوات',
'Un parcours simple, sans surprise, avec une seule personne pour vous répondre.':'مسار بسيط وواضح، مع شخص واحد يجيب عنكم.',
'Vous me parlez de votre projet':'تحدّثوني عن مشروعكم','Budget, quartier, type de bien : un appel ou un message WhatsApp suffit.':'الميزانية، الحي، نوع العقار: مكالمة أو رسالة واتساب تكفي.',
'Je sélectionne pour vous':'أنتقي لكم','Je vous propose uniquement les biens qui correspondent à vos critères.':'أقترح عليكم فقط العقارات التي تطابق معاييركم.',
'Nous visitons ensemble':'نزور معاً','Visite sur place, découverte du quartier et réponses à toutes vos questions.':'زيارة ميدانية، اكتشاف الحي، وإجابات عن كل أسئلتكم.',
'Je vous accompagne ensuite':'أرافقكم بعد ذلك','Négociation, documents à réunir et orientation vers le notaire.':'التفاوض، الوثائق المطلوبة، والتوجيه نحو الموثّق.',
'Rendez-vous':'موعد','Réservez votre visite':'احجزوا زيارتكم',
'Dites-moi quel bien vous intéresse et quand vous êtes disponible. Je vous confirme le créneau par WhatsApp.':'أخبروني بالعقار الذي يهمّكم ومتى تكونون متاحين، وأؤكد لكم الموعد عبر واتساب.',
'Choisissez un bien':'اختاروا عقاراً','Ou dites-moi simplement ce que vous cherchez.':'أو أخبروني فقط بما تبحثون عنه.',
'Proposez une date':'اقترحوا تاريخاً','Matin, après-midi ou soir, selon votre emploi du temps.':'صباحاً أو بعد الظهر أو مساءً، حسب وقتكم.',
'Je confirme sur WhatsApp':'أؤكد عبر واتساب','Vous recevez l\'adresse exacte et l\'heure de la visite.':'تصلكم العنوان الدقيق وساعة الزيارة.',
'Ne pas remplir :':'لا تملأ هذا الحقل:','Votre nom':'اسمكم','Votre téléphone':'رقم هاتفكم','Bien à visiter':'العقار المراد زيارته',
'Date souhaitée':'التاريخ المناسب','Créneau':'الفترة','Matin (9h – 12h)':'صباحاً (9 – 12)','Après-midi (13h – 17h)':'بعد الظهر (13 – 17)','Soir (17h – 19h)':'مساءً (17 – 19)',
'Message (facultatif)':'رسالة (اختياري)','Préparer ma demande de visite':'تحضير طلب الزيارة',
'Vos informations servent uniquement à répondre à votre demande de visite (loi 18-07 sur la protection des données personnelles).':'تُستعمل معلوماتكم فقط للردّ على طلب الزيارة (القانون 18-07 المتعلق بحماية المعطيات الشخصية).',
'Vous êtes propriétaire ?':'هل أنتم مالكون؟','Vendez ou louez votre bien':'بيعوا أو أجّروا عقاركم',
'Confiez-moi votre bien : je le présente avec de belles photos sur mes pages et je filtre les demandes sérieuses.':'أوكلوا إليّ عقاركم: أعرضه بصور جميلة على صفحاتي وأنتقي الطلبات الجادة.',
'Estimation du prix selon le quartier et le marché':'تقدير السعر حسب الحي والسوق','Annonce soignée sur le site, Facebook, Instagram et TikTok':'إعلان مُتقَن على الموقع وفيسبوك وإنستغرام وتيك توك',
'Visites organisées avec des acheteurs ou locataires sérieux':'زيارات منظَّمة مع مشترين أو مستأجرين جادّين','Un seul interlocuteur, des nouvelles régulières':'محاور واحد وأخبار منتظمة',
'Téléphone':'الهاتف','Je souhaite':'أرغب في','Vendre':'البيع','Louer':'الكراء','Type de bien et quartier':'نوع العقار والحي','Demander une estimation gratuite':'اطلبوا تقديراً مجانياً',
"Le message s'ouvre dans WhatsApp, prêt à envoyer. Rien n'est enregistré sur le site.":'تُفتح الرسالة في واتساب جاهزة للإرسال. لا يُحفظ أي شيء على الموقع.',
'Questions fréquentes':'أسئلة شائعة','Vos questions, mes réponses':'أسئلتكم وأجوبتي',
'La visite est-elle payante ?':'هل الزيارة مدفوعة؟','Non. Réserver une visite ne vous engage à rien : je vous donne un créneau, je vous retrouve sur place et je réponds à vos questions.':'لا. حجز زيارة لا يُلزمكم بشيء: أعطيكم موعداً، ألتقي بكم في عين المكان وأجيب عن أسئلتكم.',
'Comment réserver une visite ?':'كيف أحجز زيارة؟','Choisissez un bien, remplissez le formulaire « Réservez votre visite » ou écrivez-moi sur WhatsApp. Je vous confirme le créneau par téléphone ou message.':'اختاروا عقاراً وعبّئوا نموذج «احجزوا زيارتكم» أو راسلوني على واتساب، وأؤكد لكم الموعد هاتفياً أو برسالة.',
'Quels documents prévoir pour acheter ?':'ما الوثائق اللازمة للشراء؟',"Une pièce d'identité, et selon le bien l'acte de propriété et le livret foncier ou le document équivalent. Je vous indique la liste exacte pour chaque bien et je vous oriente vers le notaire.":'وثيقة هوية، وحسب العقار عقد الملكية والدفتر العقاري أو الوثيقة المماثلة. أحدد لكم القائمة الدقيقة لكل عقار وأوجّهكم إلى الموثّق.',
'Les photos et les prix sont-ils à jour ?':'هل الصور والأسعار محدَّثة؟','Chaque annonce est vérifiée avant publication. Les prix peuvent évoluer : contactez-moi pour confirmer le prix et la disponibilité avant de vous déplacer.':'يُراجَع كل إعلان قبل نشره. قد تتغير الأسعار: تواصلوا معي لتأكيد السعر والتوفر قبل التنقل.',
'Je veux vendre ou louer mon bien, que faire ?':'أريد بيع أو كراء عقاري، ماذا أفعل؟','Remplissez la section « Vous êtes propriétaire ? » ou écrivez-moi sur WhatsApp avec le type de bien, le quartier et le prix souhaité. Je reviens vers vous rapidement pour une estimation.':'عبّئوا قسم «هل أنتم مالكون؟» أو راسلوني على واتساب مع نوع العقار والحي والسعر المطلوب، وأعود إليكم سريعاً بتقدير.',
'Dans quelles zones travaillez-vous ?':'في أي مناطق تعملون؟','Principalement Alger et sa périphérie est (Bordj El Kifan, Bordj El Bahri, Dar El Beïda, El Marsa et alentours). Pour un autre secteur, écrivez-moi.':'أساساً الجزائر العاصمة وضواحيها الشرقية (برج الكيفان، برج البحري، الدار البيضاء، المرسى وما جاورها). لمنطقة أخرى راسلوني.',
'Parlons de votre projet':'لنتحدث عن مشروعكم','Une question sur un bien, un quartier ou un prix ? Appelez ou écrivez, je réponds personnellement.':'سؤال عن عقار أو حي أو سعر؟ اتصلوا أو راسلوني، وأجيب شخصياً.',
'Appeler':'اتصال','Écrire':'مراسلة','E-mail':'البريد الإلكتروني','Adresse':'العنوان','Bordj El Kifan, Alger':'برج الكيفان، الجزائر العاصمة',
'Scannez pour':'امسحوا الرمز','écrire sur WhatsApp':'للمراسلة عبر واتساب',
'Conseiller immobilier à Bordj El Kifan, Alger. Appartements, villas, terrains et locaux.':'مستشار عقاري في برج الكيفان، الجزائر العاصمة. شقق، فيلات، أراضٍ ومحلات.',
'Navigation':'التنقل','Vendre ou louer':'بيع أو كراء','© 2026 Urban Immo · Bordj El Kifan, Alger':'© 2026 Urban Immo · برج الكيفان، الجزائر العاصمة','Haut de page ↑':'أعلى الصفحة ↑',
}
ATTR = {'Budget, nombre de pièces, quartier souhaité…':'الميزانية، عدد الغرف، الحي المرغوب…','Ex. F3, Bordj El Kifan':'مثال: F3 برج الكيفان','Fermer':'إغلاق','Nom et prénom':'الاسم واللقب',
 'Recherche rapide':'بحث سريع','Réseaux sociaux':'مواقع التواصل','Urban Immo, accueil':'Urban Immo، الرئيسية','Urban Immo, haut de page':'Urban Immo، أعلى الصفحة','Menu':'القائمة'}

split = src.index('<script src="biens.js">')
html, js = src[:split], src[split:]

def rep_text(s, fr, ar):
    pat = re.compile(r'(>\s*)'+re.escape(fr)+r'(\s*<)')
    n = len(pat.findall(s))
    if n == 0: miss.append('texte: '+fr[:50])
    return pat.sub(lambda m: m.group(1)+ar+m.group(2), s)
for fr in sorted(H, key=len, reverse=True): html = rep_text(html, fr, H[fr])
for fr, ar in ATTR.items():
    if f'"{fr}"' not in html: miss.append('attr: '+fr)
    html = html.replace(f'"{fr}"', f'"{ar}"')

# ---------- 2) Script ----------
J = [
("ascenseur:['Ascenseur',","ascenseur:['مصعد',"),("balcon:['Balcon',","balcon:['شرفة',"),("terrasse:['Terrasse',","terrasse:['تراس',"),("jardin:['Jardin',","jardin:['حديقة',"),("garage:['Garage',","garage:['مرآب',"),("cave:['Cave / dépôt',","cave:['قبو / مخزن',"),("cuisine:['Cuisine équipée',","cuisine:['مطبخ مجهّز',"),("clim:['Climatisation',","clim:['مكيّف هواء',"),("chauffage:['Chauffage central',","chauffage:['تدفئة مركزية',"),("gaz:['Gaz de ville',","gaz:['غاز المدينة',"),("meuble:['Meublé',","meuble:['مؤثَّث',"),("gardien:['Gardien / interphone',","gardien:['حارس / مدخل مراقَب',"),("hopital:['Clinique / hôpital',","hopital:['عيادة / مستشفى',"),("mer:['Proche de la mer',","mer:['قريب من البحر',"),
("tram:['Tramway',","tram:['الترامواي',"),("metro:['Métro',","metro:['المترو',"),("mosquee:['Mosquée',","mosquee:['المسجد',"),
("vue:['Vue dégagée',","vue:['إطلالة مفتوحة',"),("calme:['Quartier calme',","calme:['حي هادئ',"),("cloture:['Clôturé',","cloture:['مسيَّج',"),
("secure:['Sécurisé',","secure:['آمن ومؤمَّن',"),("commerces:['Commerces',","commerces:['محلات تجارية',"),("ecoles:['Écoles',","ecoles:['مدارس',"),("parking:['Parking',","parking:['موقف سيارات',"),
('Le tramway à pied, sans voiture au quotidien.','الترامواي على بعد خطوات، دون الحاجة إلى السيارة يومياً.'),
('Une station de métro proche pour rejoindre le centre.','محطة مترو قريبة للوصول إلى وسط المدينة.'),
('La mosquée à quelques minutes à pied.','المسجد على بعد دقائق مشياً.'),
('Du ciel, de la lumière et pas de vis-à-vis.','سماء وضوء وبلا مقابل يحجب الرؤية.'),
('Des rues tranquilles, le bon endroit pour se reposer.','شوارع هادئة، المكان المناسب للراحة.'),
('Résidence ou propriété entièrement clôturée.','إقامة أو ملكية مسيَّجة بالكامل.'),
('Accès contrôlé et gardiennage pour votre tranquillité.','دخول مراقَب وحراسة لراحة بالكم.'),
('Marché, boulangerie et pharmacie à pied.','السوق والمخبزة والصيدلية على بعد خطوات.'),
('Crèche, école et lycée à proximité.','حضانة ومدرسة وثانوية في الجوار.'),
('Place de parking ou garage pour votre véhicule.','موقف أو مرآب لسيارتكم.'),
("`<span>${p.m2} m²</span>`","`<span>${p.m2} م²</span>`"),("`<span>${p.rooms} pièces</span>`","`<span>${p.rooms} غرف</span>`"),
("esc(p.floor)","esc(trFloor(p.floor))"),
("'<span class=\"tag ex\">Exemple</span>'","'<span class=\"tag ex\">مثال</span>'"),
('>Découvrir<','>اكتشف<'),
('>Visiter</button>','>زيارة</button>'),
('Aucun bien ne correspond à ces critères.','لا يوجد عقار يطابق هذه المعايير.'),
('Élargissez le budget ou retirez une commodité. Vous pouvez aussi me décrire ce que vous cherchez, je cherche pour vous.','وسّعوا الميزانية أو ألغوا إحدى المزايا. ويمكنكم أيضاً أن تصفوا لي ما تبحثون عنه وأبحث لكم.'),
('aria-label="Voir le détail : ','aria-label="عرض التفاصيل : '),
("'Aucun bien ne correspond'","'لا يوجد عقار مطابق'"),
("(list.length+' bien'+(list.length>1?'s':'')+(any?' correspondant'+(list.length>1?'s':''):' disponibles'))","(list.length+(any?' عقار مطابق':' عقار متاح'))"),
('De nouveaux biens arrivent très bientôt.','عقارات جديدة قريباً جداً.'),
('Écrivez-moi sur WhatsApp pour connaître les biens disponibles dès maintenant.','راسلوني على واتساب لمعرفة العقارات المتاحة الآن.'),
('aria-label="Photo précédente">‹<','aria-label="الصورة السابقة">›<'),('aria-label="Photo suivante">›<','aria-label="الصورة التالية">‹<'),
('aria-label="Photo ${i+1}"','aria-label="صورة ${i+1}"'),

(">Réserver une visite</button>",">احجز زيارة</button>"),(">Partager</button>",">مشاركة</button>"),
("'Bonjour Urban Immo, je suis intéressé(e) par : '","'السلام عليكم Urban Immo، أنا مهتم بـ : '"),("+' DA)\\nSource : site web'","+' دج)\\nالمصدر : الموقع الإلكتروني'"),
("`Bonjour Urban Immo, je souhaite ${String(f.get('o')).toLowerCase()} un bien.\\nNom : ${f.get('n')}\\nTéléphone : ${f.get('t')}\\nBien : ${f.get('b')}\\nSource : site web (espace propriétaires)`",
 "`السلام عليكم Urban Immo، أرغب في ${f.get('o')} عقار.\\nالاسم : ${f.get('n')}\\nالهاتف : ${f.get('t')}\\nالعقار : ${f.get('b')}\\nالمصدر : الموقع الإلكتروني (فضاء الملاك)`"),
("'Indiquez votre nom.'","'أدخلوا اسمكم.'"),("'Indiquez un numéro valide, par exemple 0555 12 34 56.'","'أدخلوا رقماً صحيحاً، مثلاً 0555 12 34 56.'"),("'Choisissez une date de visite.'","'اختاروا تاريخ الزيارة.'"),
("toLocaleDateString('fr-FR'","toLocaleDateString('ar-DZ-u-nu-latn'"),
("'Bonjour Urban Immo, je souhaite visiter un bien.'","'السلام عليكم Urban Immo، أرغب في زيارة عقار.'"),
("'Bien : '+(p?`${p.title}, ${p.loc} (${fmt(p.price)} DA)`:'pas encore choisi')","'العقار : '+(p?`${p.title}, ${p.loc} (${fmt(p.price)} دج)`:'لم يُحدَّد بعد')"),
("'Nom : '+name,'Téléphone : '+phone,'Date souhaitée : '+d,'Créneau : '+$('#v-slot').value","'الاسم : '+name,'الهاتف : '+phone,'التاريخ المناسب : '+d,'الفترة : '+$('#v-slot').value"),
("'Message : '+$('#v-msg')","'رسالة : '+$('#v-msg')"),
("`${p.title}, ${p.loc} (${fmt(p.price)} DA)`:'Pas encore choisi'","`${p.title}, ${p.loc} (${fmt(p.price)} دج)`:'لم يُحدَّد بعد'"),
('Pas encore choisi, je souhaite des conseils','لم أحدّد بعد، أريد نصيحة'),
("'Envoi en cours…'","'جارٍ الإرسال…'"),("'Préparer ma demande de visite'","'تحضير طلب الزيارة'"),
("'Envoyer aussi sur WhatsApp'","'أرسلوه أيضاً عبر واتساب'"),("'Envoyer sur WhatsApp'","'إرسال عبر واتساب'"),
('<b>Votre demande est envoyée.</b>','<b>تم إرسال طلبكم.</b>'),
('Je vous réponds très vite pour confirmer la visite. Pour aller plus vite, envoyez-la aussi sur WhatsApp.','أردّ عليكم سريعاً لتأكيد الزيارة. وللاستعجال أرسلوه أيضاً عبر واتساب.'),
('<b>Votre demande est prête.</b>','<b>طلبكم جاهز.</b>'),
("Elle n\\'est pas encore envoyée. Appuyez sur le bouton pour l\\'envoyer dans WhatsApp.","لم يُرسل بعد. اضغطوا على الزر لإرساله عبر واتساب."),
('>Copier le message<','>نسخ الرسالة<'),("'Message copié'","'تم نسخ الرسالة'"),("'Texte sélectionné, copiez-le'","'تم تحديد النص، انسخوه'"),
("$('#menuTxt').textContent=open?'Fermer':'Menu'","$('#menuTxt').textContent=open?'إغلاق':'القائمة'"),
("'Votre foyer, votre avenir.'","'منزلكم، مستقبلكم.'"),
("e.key==='ArrowRight')goPhoto(dlg._i+1);if(e.key==='ArrowLeft')goPhoto(dlg._i-1)","e.key==='ArrowLeft')goPhoto(dlg._i+1);if(e.key==='ArrowRight')goPhoto(dlg._i-1)"),
]
for a,b in J:
    if a not in js: miss.append('js: '+a[:60]); continue
    js = js.replace(a,b)

# données arabes pour les 8 biens d'exemple + helpers
helpers = '''<script>
/* Version arabe : traductions des biens d'exemple et des libellés */
var TAR={'Wilaya':'الولاية','Alger-Centre':'الجزائر الوسطى','Sidi M\\'Hamed':'سيدي امحمد','El Madania':'المدنية','Hamma-Anassers':'الحامة العناصر','Bab El Oued':'باب الوادي','Bologhine':'بولوغين','Casbah':'القصبة','Oued Koriche':'وادي قريش','Bir Mourad Raïs':'بئر مراد رايس','El Biar':'الأبيار','Bouzareah':'بوزريعة','Birkhadem':'برخادم','El Harrach':'الحراش','Baraki':'براقي','Oued Smar':'وادي السمار','Bourouba':'بوروبة','Hussein Dey':'حسين داي','Kouba':'القبة','Bachdjerrah':'باش جراح','Dar El Beïda':'الدار البيضاء','Bab Ezzouar':'باب الزوار','Ben Aknoun':'بن عكنون','Dely Ibrahim':'دالي إبراهيم','El Hammamet':'الحمامات','Raïs Hamidou':'رايس حميدو','Djasr Kasentina':'جسر قسنطينة','El Mouradia':'المرادية','Hydra':'حيدرة','Mohammadia':'المحمدية','Bordj El Kifan':'برج الكيفان','El Magharia':'المقرية','Beni Messous':'بني مسوس','Les Eucalyptus':'الأوكاليبتوس','Birtouta':'بئر توتة','Tessala El Merdja':'تسالة المرجة','Ouled Chebel':'أولاد شبل','Sidi Moussa':'سيدي موسى','Aïn Taya':'عين طاية','Bordj El Bahri':'برج البحري','El Marsa':'المرسى','H\\'raoua':'الهراوة','Rouïba':'الرويبة','Reghaia':'الرغاية','Aïn Benian':'عين البنيان','Staoueli':'سطاوالي','Zeralda':'زرالدة','Mahelma':'المحالمة','Rahmania':'الرحمانية','Souidania':'السويدانية','Chéraga':'الشراقة','Ouled Fayet':'أولاد فايت','El Achour':'العاشور','Draria':'الدرارية','Douera':'الدويرة','Baba Hassen':'بابا حسن','Khraicia':'الخرايسية','Saoula':'السحاولة','Aucune commune enregistrée':'لا توجد بلدية مسجلة','Toutes les wilayas':'كل الولايات','Adrar':'أدرار','Chlef':'الشلف','Laghouat':'الأغواط','Oum El Bouaghi':'أم البواقي','Batna':'باتنة','Béjaïa':'بجاية','Biskra':'بسكرة','Béchar':'بشار','Blida':'البليدة','Bouira':'البويرة','Tamanrasset':'تمنراست','Tébessa':'تبسة','Tlemcen':'تلمسان','Tiaret':'تيارت','Tizi Ouzou':'تيزي وزو','Alger':'الجزائر','Djelfa':'الجلفة','Jijel':'جيجل','Sétif':'سطيف','Saïda':'سعيدة','Skikda':'سكيكدة','Sidi Bel Abbès':'سيدي بلعباس','Annaba':'عنابة','Guelma':'قالمة','Constantine':'قسنطينة','Médéa':'المدية','Mostaganem':'مستغانم','M\\'Sila':'المسيلة','Mascara':'معسكر','Ouargla':'ورقلة','Oran':'وهران','El Bayadh':'البيض','Illizi':'إليزي','Bordj Bou Arréridj':'برج بوعريريج','Boumerdès':'بومرداس','El Tarf':'الطارف','Tindouf':'تندوف','Tissemsilt':'تيسمسيلت','El Oued':'الوادي','Khenchela':'خنشلة','Souk Ahras':'سوق أهراس','Tipaza':'تيبازة','Mila':'ميلة','Aïn Defla':'عين الدفلى','Naâma':'النعامة','Aïn Témouchent':'عين تموشنت','Ghardaïa':'غرداية','Relizane':'غليزان','Timimoun':'تيميمون','Bordj Badji Mokhtar':'برج باجي مختار','Ouled Djellal':'أولاد جلال','Béni Abbès':'بني عباس','In Salah':'عين صالح','In Guezzam':'عين قزام','Touggourt':'تقرت','Djanet':'جانت','El M\\'Ghair':'المغير','El Menia':'المنيعة',Nouveau:'جديد','Prix réduit':'سعر مخفّض',Vendu:'مباع',Loué:'مؤجَّر','Tous':'الكل','Vente':'بيع','Location':'كراء','Location vacances':'كراء موسمي','Acheter ou louer':'شراء أو كراء','Acheter':'شراء','Louer':'كراء','Vacances':'عطلات','Appartement':'شقة','Duplex':'دوبلكس','Villa':'فيلا','Niveau de villa':'طابق من فيلا','Immeuble':'عمارة','Local commercial':'محل تجاري','Local':'محل تجاري','Bureau':'مكتب','Dépôt / Hangar':'مستودع / هنغار','Terrain':'أرض','Ferme':'مزرعة','Habitat':'السكن','Commerce et professionnel':'تجاري ومهني','Terrains':'أراضٍ','Studio':'ستوديو','Neuf':'جديد','Bon état':'حالة جيدة','À rénover':'يحتاج ترميماً','En construction':'قيد الإنجاز','Semi-fini':'شبه منتهي','Acte notarié':'عقد موثَّق','Livret foncier':'دفتر عقاري','Acte administratif':'عقد إداري','Permis de construire':'رخصة البناء','Certificat de conformité':'شهادة المطابقة','Décision d’attribution':'مقرر استفادة','Prix négociable':'السعر قابل للتفاوض','Facilités de paiement':'تسهيلات في الدفع','Crédit bancaire possible':'قرض بنكي ممكن','Dans le bien':'داخل العقار','Résidence':'الإقامة','Autour du bien':'محيط العقار','M DA':'مليون دج','DA':'دج','/mois':'/شهر','/nuit':'/ليلة','m²':'م²','Choisissez Vente ou Location':'اختاروا بيعاً أو كراءً','Tous les types':'كل الأنواع','Tous types':'كل الأنواع','Toutes les communes':'كل البلديات','Tous budgets':'كل الميزانيات','Aucun minimum':'بدون حد أدنى','Aucun maximum':'بدون حد أقصى','Toutes surfaces':'كل المساحات','Tous les états':'كل الحالات','Recommandés':'الموصى بها','Prix croissant':'السعر تصاعدياً','Prix décroissant':'السعر تنازلياً','Surface décroissante':'المساحة تنازلياً','Peu importe':'لا يهم','Transaction':'المعاملة','Type':'النوع','Surface':'المساحة','Étage':'الطابق','État':'الحالة','Documents':'الوثائق','Conditions':'الشروط','Bonjour Urban Immo, voici ce que je cherche :':'السلام عليكم Urban Immo، هذا ما أبحث عنه :','Commune':'البلدية','Budget minimum':'الميزانية الدنيا','Budget maximum':'الميزانية القصوى','Surface minimale':'المساحة الدنيا','État du bien':'حالة العقار','Documents du bien':'وثائق العقار','Conditions de vente':'شروط البيع','Commodités':'المزايا','Source : site web (ma recherche)':'المصدر : الموقع الإلكتروني (طلب بحث)'};
function trFloor(f){f=String(f||'');var m;
 if(/^rez/i.test(f))return 'الطابق الأرضي';
 if(m=f.match(/^(\\d+)\\s*(?:e|er|ème)\\s*étage/i))return 'الطابق '+m[1];
 if(/^duplex/i.test(f))return 'دوبلكس';
 if(m=f.match(/^Terrain\\s+(\\d+)\\s*m²/i))return 'أرض '+m[1]+' م²';
 if(m=f.match(/^Façade\\s+(\\d+)\\s*m/i))return 'واجهة '+m[1]+' م';
 return f;}
var AR_EX={
1:{title:'شقة F4 مضيئة بإطلالة مفتوحة',loc:'برج الكيفان, الوسط',text:'صالون مزدوج الإطلالة، شرفتان، مطبخ مجهّز. الترامواي مشياً، والمسجد والسوق في الشارع نفسه.'},
2:{title:'شقة F3 في إقامة مغلقة',loc:'برج الكيفان',text:'إقامة مسيَّجة بحراسة وموقف سيارات وحي هادئ. مثالية لعائلة.'},
3:{title:'فيلا R+1 في حي هادئ',loc:'برج البحري',text:'فيلا بحديقة ومرآب، شارع هادئ وإطلالة مفتوحة. سياج كامل.'},
4:{title:'شقة F2 جديدة قرب الترامواي',loc:'باب الزوار',text:'عمارة جديدة بمصعد ومحلات ومدارس في المحيط. عملية لأول شراء.'},
5:{title:'دوبلكس F5 للعائلة',loc:'الدار البيضاء',text:'دوبلكس واسع بأربع غرف، إقامة مؤمَّنة، المسجد والمدرسة على بعد دقائق.'},
6:{title:'شقة F3 قرب المترو',loc:'حسين داي',text:'المترو والمحلات مشياً، عمارة مصونة جيداً، مثالية للعمل في الوسط.'},
7:{title:'أرض قابلة للبناء',loc:'الرويبة',text:'أرض مستوية ومهيّأة، وصول سهل. للبناء حسب مخططاتكم.'},
9:{title:'طابق من فيلا بمدخل مستقل',loc:'المرسى',text:'طابق من فيلا بمدخل مستقل وتراس، في حي سكني هادئ.'},
10:{title:'ستوديو مؤثَّث للطالب أو الشاب العامل',loc:'باب الزوار',text:'ستوديو مؤثَّث ومجهّز بمصعد، والترامواي على بعد خطوات. متاح بسرعة.'},
8:{title:'محل تجاري في شارع نشيط',loc:'برج الكيفان',text:'واجهة على شارع كثير المارة، قرب الترامواي، وعلى بعد خطوات من السوق.'}};
PROPS.forEach(function(p){if(p.example&&AR_EX[p.id]){p.commune=(p.loc||'').split(',')[0].trim();Object.assign(p,AR_EX[p.id]);}});
</script>
'''
js = js.replace('<script src="biens.js"></script>','<script src="biens.js"></script>\n'+helpers,1)

# ---------- 3) En-tête, méta, CSS RTL ----------
out = html + js
out = out.replace('<html lang="fr">','<html lang="ar" dir="rtl">',1)
out = re.sub(r'<title>.*?</title>','<title>Urban Immo | مستشار عقاري في الجزائر العاصمة</title>',out,1)
out = re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="Urban Immo، مستشار عقاري في برج الكيفان، الجزائر العاصمة. تصفّحوا الشقق والفيلات والأراضي والمحلات واحجزوا زيارتكم في دقيقتين.">',out,1)
out = re.sub(r'<meta property="og:title" content="[^"]*">','<meta property="og:title" content="Urban Immo | منزلكم، مستقبلكم.">',out,1)
out = re.sub(r'<meta property="og:description" content="[^"]*">','<meta property="og:description" content="شقق وفيلات وأراضٍ ومحلات في الجزائر العاصمة. احجزوا زيارتكم في دقيقتين.">',out,1)
out = out.replace('<link rel="canonical" href="'+URL+'">','<link rel="canonical" href="'+URL+'ar.html">')
out = out.replace('<meta property="og:url" content="'+URL+'">','<meta property="og:url" content="'+URL+'ar.html">')
out = out.replace('fr_DZ','ar_DZ')
out = out.replace('family=Cardo:','family=Cairo:wght@400;600;700;800&family=Cardo:',1)
# JSON-LD : on enlève la FAQ française (contenu différent)
out = re.sub(r'<script type="application/ld\+json">.*?</script>\n','',out,1,flags=re.S)
rtl = '''
/* ---- Version arabe (RTL) ---- */
:root{--serif:'Cairo','Segoe UI',Tahoma,sans-serif;--sans:'Cairo','Segoe UI',Tahoma,sans-serif}
html[dir=rtl] body :not(.wm):not(.wm *){letter-spacing:0!important}
html[dir=rtl] h1,html[dir=rtl] h2,html[dir=rtl] h3{line-height:1.3}
html[dir=rtl] .nav2.p{left:auto;right:12px}html[dir=rtl] .nav2.n{right:auto;left:12px}
html[dir=rtl] .steps li:not(:last-child)::after{left:auto;right:22px}
html[dir=rtl] .hcall,html[dir=rtl] .crow strong,html[dir=rtl] .pr,html[dir=rtl] .price{direction:ltr;unicode-bidi:isolate}
html[dir=rtl] .wm{direction:ltr}
html[dir=rtl] .crow{border-radius:28px 999px 999px 28px;padding:14px 14px 14px 18px}html[dir=rtl] .crow .btn{margin-left:0;margin-right:auto}html[dir=rtl] .crow:hover{transform:translateX(-6px)}
@media(max-width:480px){.lang{padding:0 10px;min-height:36px;font-size:13px;margin-inline-end:2px}.hdr-in{gap:8px}}
'''
out = out.replace('</style>', rtl+'</style>',1)
# sélecteur de langue
out = re.sub(r'<a class="lang" href="ar.html"[^>]*>[^<]*</a>','<a class="lang" href="./" hreflang="fr" lang="fr">Français</a>',out,count=1)
if 'hreflang="fr" lang="fr"' not in out: miss.append('sélecteur de langue')
(root/'ar.html').write_text(out, encoding='utf-8')

# ---------- 4) index.html : sélecteur + hreflang (idempotent) ----------
idx = src
if 'hreflang="ar"' not in idx:
    idx = idx.replace('<link rel="canonical" href="'+URL+'">','<link rel="canonical" href="'+URL+'">\n<link rel="alternate" hreflang="fr" href="'+URL+'">\n<link rel="alternate" hreflang="ar" href="'+URL+'ar.html">\n<link rel="alternate" hreflang="x-default" href="'+URL+'">',1)
    idx = idx.replace('<a class="hcall"','<a class="lang" href="ar.html" hreflang="ar" lang="ar">العربية</a>\n    <a class="hcall"',1)
    idx = idx.replace('</style>','.lang{display:inline-flex;align-items:center;min-height:40px;padding:0 14px;border:1.5px solid var(--gold);border-radius:999px;color:inherit;font:700 14px/1 var(--sans);text-decoration:none;margin-inline-end:8px;white-space:nowrap}.lang:hover{background:rgba(186,152,92,.18)}@media(max-width:480px){.lang{padding:0 10px;min-height:36px;font-size:13px;margin-inline-end:2px}.hdr-in{gap:8px}}\n</style>',1)
    (root/'index.html').write_text(idx, encoding='utf-8')
    # ar.html reçoit aussi le style .lang
    a = (root/'ar.html').read_text(encoding='utf-8')
    if '.lang{' not in a:
        a = a.replace('</style>','.lang{display:inline-flex;align-items:center;min-height:40px;padding:0 14px;border:1.5px solid var(--gold);border-radius:999px;color:inherit;font:700 14px/1 var(--sans);text-decoration:none;margin-inline-end:8px;white-space:nowrap}.lang:hover{background:rgba(186,152,92,.18)}\n</style>',1)
        (root/'ar.html').write_text(a, encoding='utf-8')
print('éléments non trouvés :', len(miss))
for m in miss: print('  -', m)

# ---------- 5) Politique de sécurité (empreintes des scripts) ----------
import runpy
runpy.run_path(str(root/'tools'/'csp.py'))
