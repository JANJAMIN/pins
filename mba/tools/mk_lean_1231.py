# 31.12.: Lean MBAQ stack - (A) trend_2026-12-31 (TOP-3 alle Maerkte H+D, Rest 1 Variante), (B) middle_child_familie (Eltern/Grosseltern/Geschwister-Set),
# (C) kombinatorik_matrix (Rolle x Sport, Luecken), (D) valentin_2027 (Paare lokal + Anti-Valentin). Basis mk_lean_1230
import sys, json, os, re
sys.path.insert(0,'/tmp/kt/kit'); import lean_kit as K
wdb=[x for l in open('/tmp/kt/wdb.txt').read().splitlines() for x in l.split(' | ') if x]
src=open('/home/claude/pins/mba/tools/mk_lean.py').read()
exec(src[src.index('def stack'):src.index('EN=K.ALL')])
EN=K.ALL; UKUS=['.com','.co.uk']; MK={'de':['.de'],'en':EN,'fr':['.fr'],'it':['.it'],'es':['.es'],'enus':UKUS}
GB={'en':'Bold mixed typography with a highlight bar. Funny modern statement for women, men, young adults, coworkers and friends.',
    'de':'Große gemischte Typo mit kräftigem Balken. Lustiger moderner Spruch für Damen, Herren, Teenager, Kollegen und Freunde.',
    'fr':'Grande typographie mixte avec une barre de couleur. Phrase drôle et moderne pour femme, homme, ados et amis.',
    'it':'Grande tipografia mista con barra colorata. Frase divertente e moderna per donna, uomo, ragazzi e amici.',
    'es':'Gran tipografía mixta con barra de color. Frase divertida y moderna para mujer, hombre, jóvenes y amigos.'}
GD={'en':'{s}. Bold funny typography in tall and heavy letters with a highlight bar. A witty modern statement for everyday humor, school, office and weekends.',
    'de':'{s}. Freche Typo aus hohen und kräftigen Buchstaben mit Balken. Ein lustiges modernes Statement für Schule, Büro, Feiern und jeden Tag.',
    'fr':'{s}. Typographie audacieuse avec des lettres hautes et épaisses et une barre de couleur. Une phrase moderne pleine d humour pour tous les jours.',
    'it':'{s}. Tipografia audace con lettere alte e spesse e una barra colorata. Una frase moderna e ironica per la scuola, l ufficio e tutti i giorni.',
    'es':'{s}. Tipografía llamativa con letras altas y gruesas y una barra de color. Una frase moderna con humor para la escuela, la oficina y cada día.'}
def mk(lang,i,l,t,s,shades=('dark','light'),mkt=None,brand=None,b2=None,desc=None,grp=''):
    out=[]; seen=set(); tw=[]
    for w in t.split():
        k=re.sub(r'[^a-zäöüßéèêàçñíóú]','',w.lower())
        if len(k)>2 and k in seen: continue
        seen.add(k); tw.append(w)
    t=' '.join(tw)
    for sh in shades:
        L=lang if lang!='enus' else 'en'
        r=stack(i+(' H' if sh=='light' else ''),l,mkt or MK[lang],L,t,s+' - '+(b2 or GB[L]).split('. ')[-1],sh)
        r['b2']=b2 or GB[L]; r['desc']=(desc or GD[L]).format(s=s)
        if brand: r['brand']=brand
        r['grp']=grp; out.append(K.check_row(r))
    return out
rows=[]
# (A) TREND trend_2026-12-31 - TOP-3 (Aura, Menschgemacht, Grandma-Core) H+D in allen genannten Maerkten
TR=[('en','TrendAuraFarmer',['PROFESSIONAL','AURA','FARMER'],'Professional Aura Farmer Funny Slang Gen Z Humor','Professional aura farmer'),
 ('de','TrendIchFarmeAura',['ICH','FARME','AURA'],'Ich Farme Aura Lustiger Spruch Jugendsprache Teenager','Ich farme Aura'),
 ('fr','TrendTropDAura',["J'AI",'TROP',"D'AURA"],'J Ai Trop D Aura Drôle Phrase Ado Humour Moderne',"J'ai trop d'aura"),
 ('it','TrendAuraMassimo',['AURA','AL','MASSIMO'],'Aura Al Massimo Divertente Frase Ragazzi Slang','Aura al massimo'),
 ('es','TrendFarmeandoAura',['SIEMPRE','FARMEANDO','AURA'],'Siempre Farmeando Aura Divertido Frase Jóvenes Humor','Siempre farmeando aura'),
 ('en','TrendMadeByHuman',['MADE','BY A','HUMAN'],'Made By A Human Funny Anti AI Statement Tech Humor','Made by a human'),
 ('de','TrendMenschNullKI',['100 % MENSCH','0 %','KI'],'Ganz Mensch Null KI Lustiger Spruch Technik','100 % Mensch, 0 % KI'),
 ('fr','TrendHumainZeroIA',['100 %','HUMAIN','ZÉRO IA'],'Humain Zéro IA Drôle Phrase Technologie Moderne','100 % humain, zéro IA'),
 ('it','TrendUmanoZeroIA',['100%','UMANO','ZERO IA'],'Totalmente Umano Zero IA Divertente Tecnologia','100% umano, zero IA'),
 ('es','TrendHumanoCeroIA',['100%','HUMANO','CERO IA'],'Totalmente Humano Cero IA Divertido Tecnología','100% humano, cero IA'),
 ('enus','TrendMahjongCardio',['MAHJONG','IS MY','CARDIO'],'Mahjong Is My Cardio Funny Tile Game Night Humor','Mahjong is my cardio'),
 ('enus','TrendGrandmaApproved',['GRANDMA','APPROVED','HOBBIES'],'Grandma Approved Hobbies Funny Crafting Knitting Humor','Grandma approved hobbies'),
 ('enus','TrendCraftNightCrew',['CRAFT','NIGHT','CREW'],'Craft Night Crew Funny Crafting Knitting Hobby Humor','Craft night crew'),
 ('de','TrendOmaGeprueft',['MEINE HOBBYS SIND','OMA','GEPRÜFT'],'Meine Hobbys Sind Oma Geprüft Lustig Handarbeit Stricken','Meine Hobbys sind Oma-geprüft')]
for lang,i,l,t,s in TR: rows+=mk(lang,i,l,t,s,grp='trend')
# Rest je 1 Variante (dunkel, ausser hell bei Food)
TR2=[('enus','TrendSleepmaxxing',['CURRENTLY','SLEEP','MAXXING'],'Currently Sleepmaxxing Funny Nap Lazy Slang Humor','Currently sleepmaxxing','dark'),
 ('enus','TrendBeigeFlag',['NOT A RED FLAG','JUST','BEIGE'],'Not A Red Flag Just Beige Funny Dating Slang Humor','Not a red flag, just beige','dark'),
 ('enus','TrendSideQuest',['CURRENTLY ON A','SIDE','QUEST'],'Currently On A Side Quest Funny Gamer Slang Humor','Currently on a side quest','dark'),
 ('de','TrendDasIstPeak',['DAS','IST','PEAK'],'Das Ist Peak Lustiger Spruch Jugendwort Teenager Humor','Das ist Peak','dark'),
 ('de','TrendKurzVormCrashout',['KURZ','VORM','CRASHOUT'],'Kurz Vorm Crashout Lustiger Spruch Jugendwort Büro','Kurz vorm Crashout','dark'),
 ('de','TrendAllesGuteKaese',['ALLES','GUTE','KÄSE'],'Alles Gute Käse Lustiger Spruch Jugendwort Teenager','Alles gute Käse','dark'),
 ('enus','TrendPoweredByBeans',['POWERED','BY','BEANS'],'Powered By Beans Funny Food Fiber Healthy Humor','Powered by beans','light'),
 ('enus','TrendPillowFort',['PILLOW','FORT','BOSS'],'Pillow Fort Boss Funny Kidult Cozy Sleepover Humor','Pillow fort boss','dark'),
 ('enus','TrendMocktailEra',['IN MY','MOCKTAIL','ERA'],'In My Mocktail Era Funny Sober Curious Drinks Humor','In my mocktail era','light'),
 ('enus','TrendYearOfGoat',['YEAR OF','THE GOAT','2027'],'Year Of The Goat 2027 Lunar Zodiac Chinese Calendar','Year of the goat 2027','dark'),
 ('fr','TrendJaiEuLaFeve',["J'AI",'EU LA','FÈVE'],'J Ai Eu La Fève Drôle Galette Des Rois Janvier Humour',"J'ai eu la fève",'light'),
 ('fr','TrendJaimeCrepes',["J'AIME",'LES','CRÊPES'],'J Aime Les Crêpes Drôle Gourmand Février Chandeleur','J\'aime les crêpes','light'),
 ('enus','TrendRugbyDay',['SATURDAY IS','RUGBY','DAY'],'Saturday Is Rugby Day Funny Rugby Fan Weekend Humor','Saturday is rugby day','dark'),
 ('enus','TrendRunsOnHaggis',['RUNS','ON','HAGGIS'],'Runs On Haggis Funny Scottish Food Burns Night Humor','Runs on haggis','dark'),
 ('enus','TrendScratchClub',['MADE FROM','SCRATCH','CLUB'],'Made From Scratch Club Funny Home Cooking Baking Humor','Made from scratch club','light'),
 ('enus','TrendResolutionNaps',['MY RESOLUTION','MORE','NAPS'],'My Resolution More Naps Funny January Lazy Humor','My resolution: more naps','dark'),
 ('de','TrendVorsatzSofa',['MEIN VORSATZ','MEHR','SOFA'],'Mein Vorsatz Mehr Sofa Lustiger Spruch Neujahr Faul','Mein Vorsatz: mehr Sofa','dark')]
for lang,i,l,t,s,sh in TR2: rows+=mk(lang,i,l,t,s,(sh,),grp='trend')
# (B) MIDDLE CHILD FAMILIE (.com+.co.uk H+D) + DE-Test
MB='Funny family humor for parents, grandparents and siblings of the middle kid - matching family outfits for reunions, holidays and birthdays.'
MD='{s}. Bold funny typography for the family of the middle kid. A witty sibling and parent statement for matching family outfits, reunions, holidays and everyday humor.'
MCF=[('MomOfMiddleChild',['MOM OF THE','MIDDLE','CHILD'],'Mom Of The Middle Child Funny Family Sibling Humor','Mom of the middle child'),
 ('DadOfMiddleChild',['DAD OF THE','MIDDLE','CHILD'],'Dad Of The Middle Child Funny Family Sibling Humor','Dad of the middle child'),
 ('ProudMomMiddleChild',['PROUD MOM OF','THE MIDDLE','CHILD'],'Proud Mom Of The Middle Child Funny Family Humor','Proud mom of the middle child'),
 ('ProudDadMiddleChild',['PROUD DAD OF','THE MIDDLE','CHILD'],'Proud Dad Of The Middle Child Funny Family Humor','Proud dad of the middle child'),
 ('GrandmaMiddleChild',['GRANDMA OF THE','MIDDLE','CHILD'],'Grandma Of The Middle Child Funny Family Humor','Grandma of the middle child'),
 ('GrandpaMiddleChild',['GRANDPA OF THE','MIDDLE','CHILD'],'Grandpa Of The Middle Child Funny Family Humor','Grandpa of the middle child'),
 ('SetTheMiddleChild',['I AM','THE MIDDLE','CHILD'],'I Am The Middle Child Funny Matching Sibling Set','I am the middle child'),
 ('SetTheOldestChild',['I AM','THE OLDEST','CHILD'],'I Am The Oldest Child Funny Matching Sibling Set','I am the oldest child'),
 ('SetTheYoungestChild',['I AM','THE YOUNGEST','CHILD'],'I Am The Youngest Child Funny Matching Sibling Set','I am the youngest child'),
 ('SetTheFavoriteChild',['I AM','THE FAVORITE','CHILD'],'I Am The Favorite Child Funny Matching Sibling Set','I am the favorite child'),
 ('SetTheOnlyChild',['I AM','THE ONLY','CHILD'],'I Am The Only Child Funny Sibling Family Humor','I am the only child')]
for i,l,t,s in MCF: rows+=mk('enus',i,l,t,s,brand='Sibling Humor Studio',b2=MB,desc=MD,grp='middle')
DB='Lustiger Familien-Humor für Eltern und Geschwister des mittleren Kindes - Partnerlook für Familienfeiern, Geburtstage und jeden Tag.'
DD='{s}. Freche Typo für die Familie des Sandwichkindes. Ein lustiges Statement für Mama, Papa und Geschwister im Partnerlook, für Familienfeiern und jeden Tag.'
for i,l,t,s in [('MamaVomSandwichkind',['MAMA VOM','SANDWICH','KIND'],'Mama Vom Sandwichkind Lustig Familie Geschwister','Mama vom Sandwichkind'),
 ('PapaVomSandwichkind',['PAPA VOM','SANDWICH','KIND'],'Papa Vom Sandwichkind Lustig Familie Geschwister','Papa vom Sandwichkind'),
 ('LiebeMittleresKind',['ICH LIEBE','MEIN MITTLERES','KIND'],'Ich Liebe Mein Mittleres Kind Lustig Familie Eltern','Ich liebe mein mittleres Kind')]:
    rows+=mk('de',i,l,t,s,brand='Geschwister Humor Studio',b2=DB,desc=DD,grp='middle')
# (C) KOMBINATORIK-MATRIX Rolle x Sport (dunkel, .com+.co.uk), nur Luecken
have={K.norm(x) for x in wdb}; hv=' | '.join(have)
ROL=['Grandpa','Grandma','Dad','Mom','Aunt','Uncle','Nana','Papa','Gigi','Pop Pop','Big Sister','Big Brother','Bonus Mom','Bonus Dad','Cousin','Godmother','Godfather']
SPO=['Wrestling','Theater','Volleyball','Softball','Baseball','Basketball','Football','Soccer','Hockey','Lacrosse','Swim','Track','Cross Country','Cheer','Dance','Gymnastics',
     'Tennis','Golf','Bowling','Marching Band','Choir','Orchestra','Robotics','Debate','Chess Club','Rodeo','Rowing','Fencing','Water Polo','Esports','Figure Skating','Ski Team','Equestrian']
ACT={'Theater','Marching Band','Choir','Orchestra','Robotics','Debate','Chess Club','Dance','Cheer','Esports','Equestrian','Ski Team','Figure Skating','Rodeo','Rowing','Swim','Track','Cross Country','Gymnastics','Fencing'}
EVT={'Theater':'show','Marching Band':'halftime show','Choir':'concert','Orchestra':'concert','Robotics':'competition','Debate':'tournament','Chess Club':'tournament','Rodeo':'rodeo',
     'Swim':'meet','Track':'meet','Cross Country':'race','Gymnastics':'meet','Dance':'recital','Cheer':'competition','Esports':'tournament','Figure Skating':'competition','Ski Team':'race','Equestrian':'show','Rowing':'regatta','Fencing':'bout'}
gaps=[]
for ro in ROL:
    for sp in SPO:
        a=K.norm(f'{sp} {ro}'); b=K.norm(f'{ro} of a {sp}'); c=K.norm(f'{sp.replace(" ","")}{ro.replace(" ","")}')
        if a in hv or b in hv or c in hv: continue
        gaps.append((ro,sp))
print('Matrix-Luecken',len(gaps))
NMAT=int(os.environ.get('NMAT','48'))
for n,(ro,sp) in enumerate(gaps[:NMAT]):
    ev=EVT.get(sp,'game'); kid='KID' if sp in ACT else 'PLAYER'
    if n%2==0: l=['PROUD',sp.upper(),ro.upper()]; s=f'Proud {sp} {ro}'; i=f'MatProud{sp}{ro}'.replace(' ','')
    else:
        art='AN' if sp[0] in 'AEIOU' else 'A'
        l=[ro.upper()+' OF '+art,sp.upper(),kid]; s=f'{ro} of {art.lower()} {sp} {kid.lower()}'; i=f'Mat{ro}OfA{sp}{kid.title()}'.replace(' ','')
    t=(s.title() if n%2 else s)+' Family Fan Support'
    ws=[];
    for w in t.split():
        if w.lower() in [x.lower() for x in ws]: continue
        if len(' '.join(ws+[w]))<=60: ws.append(w)
    t=' '.join(ws)
    rows+=mk('enus',i,l,t,s,('dark',),brand='Varsity Family Studio',b2=f'Bold varsity style typography for the loudest {ro.lower()} in the stands - for every {ev}, season opener, senior night and team photo.',
             desc='{s}. Bold sporty typography for a proud '+ro.lower()+' who never misses a '+sp.lower()+' '+ev+'. Great for game day, tournaments, senior night and the whole season.',grp='matrix')
# DE Matrix (dunkel, .de)
DSP=[('Schwimm','Schwimmen'),('Reit','Reiten'),('Judo','Judo'),('Tischtennis','Tischtennis'),('Tanz','Tanzen'),('Leichtathletik','Leichtathletik')]
for k,full in DSP:
    for ro,adj in (('Opa','STOLZER'),('Oma','STOLZE')):
        s=f'{adj.title()} {k} {ro}'; i=f'MatDE{k}{ro}'
        if K.norm(f'{k} {ro}') in hv or K.norm(f'{k}{ro}') in hv: continue
        rows+=mk('de',i,[adj,k.upper(),ro.upper()],f'{s} Lustig Verein Wettkampf Enkel Fan',s,('dark',),brand='Vereinsfamilie Studio',
                 b2=f'Kräftige Vereins-Typo für Großeltern, die keinen Wettkampf und kein Training der Enkel beim {full} verpassen.',
                 desc='{s}. Sportliche Typo im Vereinsstil für stolze Großeltern am Rand. Für Wettkampf, Turnier, Vereinsfest und jeden Besuch beim '+full+'.',grp='matrix')
# (D) VALENTIN 2027 - Paare in Landessprache + Anti-Valentin (bis 20.01.)
VB={'en':'Cute love typography for couples, partners and anniversaries - matching outfits for Valentines Day, date night and every day together.',
    'de':'Liebevolle Typo für Paare, Ehepaare und Jahrestage - Partnerlook zum Valentinstag, für Date-Abende und jeden Tag zu zweit.',
    'fr':'Typographie d amour pour couples et anniversaires de mariage - tenue assortie pour la Saint-Valentin et tous les jours à deux.',
    'it':'Tipografia d amore per coppie e anniversari - look di coppia per San Valentino, le serate insieme e tutti i giorni.',
    'es':'Tipografía de amor para parejas y aniversarios - look de pareja para San Valentín, citas y cada día juntos.'}
VD={'en':'{s}. Bold love typography with a highlight bar for couples. A sweet matching statement for Valentines Day, anniversaries, honeymoon and date night.',
    'de':'{s}. Kräftige Liebes-Typo mit Balken für Paare. Ein süßes Partnerlook-Statement zum Valentinstag, Jahrestag, für Flitterwochen und Date-Abende.',
    'fr':'{s}. Typographie d amour audacieuse avec une barre de couleur. Une tenue de couple pour la Saint-Valentin, les anniversaires et la lune de miel.',
    'it':'{s}. Tipografia d amore audace con barra colorata. Un look di coppia per San Valentino, anniversari, luna di miele e serate romantiche.',
    'es':'{s}. Tipografía de amor llamativa con barra de color. Un look de pareja para San Valentín, aniversarios, luna de miel y citas.'}
VA=[('de','ValIchLiebeMeineFrau',['ICH LIEBE','MEINE','FRAU'],'Ich Liebe Meine Frau Valentinstag Partnerlook Ehemann','Ich liebe meine Frau'),
 ('de','ValIchLiebeMeinenMann',['ICH LIEBE','MEINEN','MANN'],'Ich Liebe Meinen Mann Valentinstag Partnerlook Ehefrau','Ich liebe meinen Mann'),
 ('fr','ValJaimeMaFemme',["J'AIME",'MA','FEMME'],'J Aime Ma Femme Saint Valentin Couple Assorti Mari',"J'aime ma femme"),
 ('fr','ValJaimeMonMari',["J'AIME",'MON','MARI'],'J Aime Mon Mari Saint Valentin Couple Assorti Épouse',"J'aime mon mari"),
 ('it','ValAmoMiaMoglie',['AMO','MIA','MOGLIE'],'Amo Mia Moglie San Valentino Coppia Marito Amore','Amo mia moglie'),
 ('it','ValAmoMioMarito',['AMO','MIO','MARITO'],'Amo Mio Marito San Valentino Coppia Moglie Amore','Amo mio marito'),
 ('es','ValAmoAMiEsposa',['AMO A','MI','ESPOSA'],'Amo A Mi Esposa San Valentín Pareja Esposo Amor','Amo a mi esposa'),
 ('es','ValAmoAMiEsposo',['AMO A','MI','ESPOSO'],'Amo A Mi Esposo San Valentín Pareja Esposa Amor','Amo a mi esposo')]
for lang,i,l,t,s in VA: rows+=mk(lang,i,l,t,s,brand={'de':'Liebe Zu Zweit Studio'}.get(lang),b2=VB[lang],desc=VD[lang],grp='valentin')
AV=[('ValAllergicToValentines',['ALLERGIC TO','VALENTINES','DAY'],'Allergic To Valentines Day Funny Anti Single Humor','Allergic to Valentines Day'),
 ('ValMyValentineIsPizza',['MY VALENTINE','IS','PIZZA'],'My Valentine Is Pizza Funny Anti Valentines Single Food','My Valentine is pizza'),
 ('ValIHaveADog',['VALENTINE?','I HAVE A','DOG'],'Valentine I Have A Dog Funny Anti Valentines Dog Mom Dad','Valentine? I have a dog'),
 ('ValIHaveACat',['VALENTINE?','I HAVE A','CAT'],'Valentine I Have A Cat Funny Anti Valentines Cat Mom Dad','Valentine? I have a cat'),
 ('ValGalentinesCrew',['GALENTINES','DAY','CREW'],'Galentines Day Crew Funny Best Friends Girls Night','Galentines day crew')]
AB='Funny anti Valentines Day humor for singles, pet lovers, foodies and best friends - for February 14, girls night and every lazy weekend.'
AD='{s}. Bold funny typography with a highlight bar. A witty anti Valentines statement for happy singles, best friends, pet parents and snack lovers.'
for i,l,t,s in AV: rows+=mk('enus' if 'Galentine' in i else 'en',i,l,t,s,('dark',) if 'Galentine' in i else ('dark','light'),brand='Sarcastic Saying Studio',b2=AB,desc=AD,grp='valentin')
# Dubletten
keep,drop=K.dedupe(rows,wdb)
for r in list(keep):
    s=K.norm(' '.join(p[0] for p in r['params']['lines']))
    if s in have: print('TEXTDUP',r['id']); keep.remove(r)
for r in keep:
    assert len(r['desc'])>=75 and len(r['title'])<=60, r['id']
    assert not re.search(r'gift|geschenk|cadeau|regalo',r['title']+r['b1']+r['b2']+r['desc'],re.I), r['id']
    assert not re.search(r'aperol|campari|stanley|grinch|disney|marvel|dry january|veganuary|fifa',json.dumps(r),re.I), r['id']
from collections import Counter
print(len(rows),'keep',len(keep),'drop',[d['id'] for d in drop],Counter(r['grp'] for r in keep))
os.makedirs('/tmp/kt/lean31',exist_ok=True)
for g in ('trend','middle','matrix','valentin'):
    K.save([r for r in keep if r['grp']==g],f'/tmp/kt/lean31/{g}.json')
