import sys, json, os
sys.path.insert(0,'/tmp/kt/kit'); import lean_kit as K
wdb=[x for l in open('/tmp/kt/wdb.txt').read().splitlines() for x in l.split(' | ') if x]
src=open('/home/claude/pins/mba/tools/mk_lean.py').read()
exec(src[src.index('def stack'):src.index('EN=K.ALL')])
EN=K.ALL
# Valentinstag EN (bis 15.12.), eigene Sprueche
V=[('ValSnackPartner',['MY FAVORITE','SNACK','PARTNER'],'My Favorite Snack Partner Cute Valentines Day Foodie Couple','My favorite snack partner - cute Valentines Day quote for foodie couples, movie nights and late night snacks.'),
 ('ValCoffeeCuddles',['COFFEE FIRST','THEN','CUDDLES'],'Coffee First Then Cuddles Funny Valentines Day Couple Love','Coffee first, then cuddles - funny Valentines Day quote for coffee lovers, sleepy couples and cozy mornings.'),
 ('ValPlayerTwo',['PLAYER ONE','NEEDS','PLAYER TWO'],'Player Two Wanted Cute Valentines Day Gamer Couple Love','Player one needs player two - cute Valentines Day quote for gamer couples, video game fans and best teammates.'),
 ('ValStillPickYou',['I WOULD','STILL PICK','YOU'],'I Would Still Pick You Cute Valentines Day Romantic Couple','I would still pick you - cute Valentines Day quote for husbands, wives, partners and longtime couples.'),
 ('ValBlanketThief',['PROFESSIONAL','BLANKET','THIEF'],'Professional Blanket Thief Funny Valentines Day Couple Cozy','Professional blanket thief - funny Valentines Day quote for cozy couples, cold feet and winter nights together.'),
 ('ValWhereToEat',["STILL CAN'T",'DECIDE WHERE','TO EAT'],"Still Can't Decide Where To Eat Funny Valentines Day Couple",'Still cannot decide where to eat - funny Valentines Day quote for married couples, foodies and date night.')]
S=[('CouchPlans',['MY PLANS','INVOLVE','THE COUCH'],'My Plans Involve The Couch Funny Sarcastic Homebody Humor','My plans involve the couch - funny sarcastic quote for homebodies, introverts and lazy weekend fans.'),
 ('SnackTester',['PROFESSIONAL','SNACK','TESTER'],'Professional Snack Tester Funny Sarcastic Foodie Humor','Professional snack tester - funny sarcastic quote for foodies, snack lovers, kids and hungry coworkers.'),
 ('AdultingNoManual',['ADULTING','WITHOUT','A MANUAL'],'Adulting Without A Manual Funny Sarcastic Grown Up Humor','Adulting without a manual - funny sarcastic quote for young adults, students and new grown ups.'),
 ('ExcuseMaker',['CERTIFIED','EXCUSE','MAKER'],'Certified Excuse Maker Funny Sarcastic Lazy Humor Saying','Certified excuse maker - funny sarcastic quote for procrastinators, lazy friends and honest coworkers.'),
 ('QuietTimeWork',['WILL WORK','FOR','QUIET TIME'],'Will Work For Quiet Time Funny Sarcastic Introvert Humor','Will work for quiet time - funny sarcastic quote for introverts, busy parents and tired coworkers.')]
DEV=[('ValHerzPizza',['MEIN HERZ','SCHLÄGT FÜR DICH','UND PIZZA'],'Mein Herz Schlägt Für Dich Und Pizza Lustig Valentinstag','Mein Herz schlägt für dich und Pizza - lustiger Spruch zum Valentinstag für verliebte Paare und Pizza-Fans.'),
 ('ValPommesKlauen',['DU DARFST','MEINE POMMES','KLAUEN'],'Du Darfst Meine Pommes Klauen Lustig Valentinstag Liebe','Du darfst meine Pommes klauen - lustiger Spruch zum Valentinstag für Paare, Freundin, Freund und Ehepaare.'),
 ('ValSofaPartner',['OFFIZIELLER','SOFA','PARTNER'],'Offizieller Sofa Partner Lustig Valentinstag Paar Couch','Offizieller Sofa Partner - lustiger Spruch zum Valentinstag für gemütliche Paare und Serienabende zu zweit.'),
 ('HalbtagsMotiviert',['HEUTE NUR','HALBTAGS','MOTIVIERT'],'Heute Nur Halbtags Motiviert Lustiger Spruch Büro Humor','Heute nur halbtags motiviert - lustiger Spruch für Kollegen im Büro, Morgenmuffel und ehrliche Faulpelze.'),
 ('LieblingssportAufschieben',['MEIN','LIEBLINGSSPORT','AUFSCHIEBEN'],'Mein Lieblingssport Aufschieben Lustiger Spruch Faul Humor','Mein Lieblingssport: Aufschieben - lustiger Spruch für Sofa-Fans, Studenten und alle, die morgen anfangen.'),
 ('KaffeeReinMotzenRaus',['KAFFEE REIN','MOTZEN','RAUS'],'Kaffee Rein Motzen Raus Lustiger Spruch Morgenmuffel Büro','Kaffee rein, Motzen raus - lustiger Spruch für Morgenmuffel, Kaffee-Fans und müde Kollegen im Büro.')]
rows=[stack(i,l,EN,'en',t,b) for i,l,t,b in V+S]+[stack(i,l,['.de'],'de',t,b) for i,l,t,b in DEV]
# KARNEVAL (saisonplan_2027 Punkt 1, Upload 07.12.-15.01.): eigene Sprueche, hell + dunkel
KB2={'de':'Freche Karnevals-Typo mit kräftigem Balken. Lustiger Spruch für Jecken, Narren, Damen, Herren und Kinder an Fasching und Rosenmontag.',
     'en':'Bold mixed typography with a highlight bar. Funny carnival saying for party people, women, men and kids at costume parties and parades.',
     'fr':'Grande typographie avec une barre de couleur. Phrase drôle pour le carnaval, pour femme, homme et enfant, défilés et fêtes déguisées.',
     'it':'Grande tipografia con barra colorata. Frase divertente per il Carnevale, per donna, uomo e bambini, feste in maschera e sfilate.',
     'es':'Gran tipografía con barra de color. Frase divertida de carnaval para mujer, hombre y niños, desfiles y fiestas de disfraces.'}
KDS={'de':'{s}. Lustiger Karnevals-Spruch in kräftiger Typo für Jecken, Narren und alle, die an Weiberfastnacht, Rosenmontag und im Straßenkarneval gern feiern.',
     'en':'{s}. Funny carnival saying in bold mixed typography for party people, parade fans and everyone who loves costume parties and Mardi Gras season.',
     'fr':'{s}. Phrase drôle en typographie audacieuse pour le carnaval, les défilés, les fêtes déguisées et tous ceux qui aiment faire la fête.',
     'it':'{s}. Frase divertente in tipografia audace per il Carnevale, le sfilate, le feste in maschera e chi ama far festa con gli amici.',
     'es':'{s}. Frase divertida en tipografía llamativa para el carnaval, los desfiles, las fiestas de disfraces y quien ama la fiesta.'}
MK={'de':['.de'],'en':EN,'fr':['.fr'],'it':['.it'],'es':['.es']}
KA=[('de','KarnKostuemInWaesche',['MEIN KOSTÜM','IST IN DER','WÄSCHE'],'Mein Kostüm Ist In Der Wäsche Lustig Karneval Fasching'),
 ('de','KarnJeckSeitGeburt',['JECK','SEIT','GEBURT'],'Jeck Seit Geburt Lustig Karneval Fasching Köln Narren'),
 ('de','KarnFuenfteJahreszeit',['DIE FÜNFTE','JAHRESZEIT','IST MEINE'],'Die Fünfte Jahreszeit Ist Meine Lustig Karneval Fasching'),
 ('de','KarnBuetzchenKamelle',['BÜTZCHEN','NUR GEGEN','KAMELLE'],'Bützchen Nur Gegen Kamelle Lustig Karneval Köln Jeck Narr'),
 ('de','KarnNarrenfreiheit',['NARREN','FREIHEIT','HAB ICH IMMER'],'Narrenfreiheit Hab Ich Immer Lustig Karneval Fasching Jeck'),
 ('en','CarnMaskOn',['MASK ON','WORRIES','OFF'],'Mask On Worries Off Funny Carnival Mardi Gras Party Parade'),
 ('en','CarnSequinsDressCode',['SEQUINS','ARE MY','DRESS CODE'],'Sequins Are My Dress Code Funny Carnival Mardi Gras Party'),
 ('fr','CarnaConfettisCheveux',['DES CONFETTIS','DANS LES','CHEVEUX'],'Des Confettis Dans Les Cheveux Drôle Carnaval Fête Défilé'),
 ('it','CarneMascheraPronta',['MASCHERA','PRONTA','DA MESI'],'Maschera Pronta Da Mesi Divertente Carnevale Festa Sfilata'),
 ('es','CarnaConfetiZapatos',['CONFETI','HASTA EN','LOS ZAPATOS'],'Confeti Hasta En Los Zapatos Divertido Carnaval Fiesta')]
for lang,i,l,t in KA:
    s=' '.join(l); s=s[0]+s[1:].lower()
    for sh in ('dark','light'):
        r=stack(i+(' H' if sh=='light' else ''),l,MK[lang],lang,t,t.split(' Lustig')[0].split(' Funny')[0].split(' Drôle')[0].split(' Divertente')[0].split(' Divertido')[0]+' - '+KB2[lang].split('. ')[1],sh)
        r['b2']=KB2[lang]; r['desc']=KDS[lang].format(s=s); rows.append(K.check_row(r))
# neue_familien (1) Geburtsjahr hell DE/FR/IT/ES: restliche Jahrgaenge
for y in range(1946,2009):
    for lang in ('de','fr','it','es'): rows+=K.birthday(y,lang,'light')
# inhaltliche Naeh-Dubletten zu bestehenden Designs (ComfortZoneCouch/CouchInspector, ValPommesTeilen, ValDuIchSofa, KarnKostuemWaesche) raus
EXCL={'STACK CouchPlans','STACK ValPommesKlauen','STACK ValSofaPartner','STACK KarnKostuemInWaesche','STACK KarnKostuemInWaesche H'}
rows=[r for r in rows if r['id'] not in EXCL]
keep,drop=K.dedupe(rows,wdb); ids=[r['id'] for r in keep]; assert len(ids)==len(set(ids))
txt={K.norm(x) for x in wdb}
for r in keep:
    if r['style']!='stack': continue
    s=K.norm(' '.join(p[0] for p in r['params']['lines']))
    if s in txt: print('TEXTDUP',r['id'])
import re
for r in keep:
    assert len(r['desc'])>=75 and len(r['title'])<=60, r['id']
    assert not re.search(r'gift|geschenk|cadeau|regalo',r['title']+r['b1']+r['b2']+r['desc'],re.I), r['id']
print(len(rows),'keep',len(keep),'drop',len(drop),[d['id'] for d in drop if not d['id'].startswith('BDAY')])
os.makedirs('/tmp/kt/lean11',exist_ok=True); K.save(keep,'/tmp/kt/lean11/L11.json')
