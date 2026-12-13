import sys, json, os
sys.path.insert(0,'/tmp/kt/kit'); import lean_kit as K
wdb=[x for l in open('/tmp/kt/wdb.txt').read().splitlines() for x in l.split(' | ') if x]
src=open('/home/claude/pins/mba/tools/mk_lean.py').read()
exec(src[src.index('def stack'):src.index('EN=K.ALL')])
EN=K.ALL
# Valentinstag EN/DE (letzte Ergaenzung, Upload durch Jan 14.12. < Uploadschluss 15.12.), eigene Sprueche
V=[('ValExtraCheese',['YOU HAD ME','AT EXTRA','CHEESE'],'You Had Me At Extra Cheese Funny Valentines Day Pizza Lover','You had me at extra cheese - funny Valentines Day quote for pizza loving couples and cheesy romantics.'),
 ('ValSnackPartner',['MY FAVORITE','SNACK','PARTNER'],'My Favorite Snack Partner Funny Valentines Day Couple','My favorite snack partner - funny Valentines Day quote for foodie couples, movie nights and late night cravings.'),('ValBlanketHog',['I STILL LOVE YOU','BLANKET','HOG'],'I Still Love You Blanket Hog Funny Valentines Day Couple','I still love you, blanket hog - funny Valentines Day quote for couples who fight over the covers every night.'),
 ('ValLastFry',['I WOULD SHARE','MY LAST','FRY'],'I Would Share My Last Fry Funny Valentines Day Foodie','I would share my last fry - funny Valentines Day quote for foodie couples, fast food fans and true romantics.'),
 ('ValSnoreAnyway',['YOU SNORE','I STAY','ANYWAY'],'You Snore I Stay Anyway Funny Valentines Day Couple Humor','You snore, I stay anyway - funny Valentines Day quote for married couples, honest partners and light sleepers.')]
S=[('ProfessionalOverthinker',['PROFESSIONAL','OVER','THINKER'],'Professional Over Thinker Funny Sarcastic Anxious Humor','Professional over thinker - funny sarcastic quote for worriers, planners and everyone who replays every conversation.'),
 ('LowBatteryHuman',['LOW BATTERY','PLEASE','RECHARGE'],'Low Battery Please Recharge Funny Sarcastic Tired Humor','Low battery, please recharge - funny sarcastic quote for tired parents, students, night owls and nap lovers.'),
 ('MeetingEmail',['THIS MEETING','COULD HAVE BEEN','AN EMAIL'],'This Meeting Could Have Been An Email Funny Office Humor','This meeting could have been an email - funny sarcastic quote for coworkers, managers and office workers.'),
 ('EverythingTotallyFine',['EVERYTHING','IS TOTALLY','FINE'],'Everything Is Totally Fine Funny Sarcastic Chaos Humor','Everything is totally fine - funny sarcastic quote for busy moms, teachers, nurses and chaotic weeks.'),
 ('SocialBatteryDead',['MY SOCIAL','BATTERY','IS DEAD'],'My Social Battery Is Dead Funny Sarcastic Introvert','My social battery is dead - funny sarcastic quote for introverts, homebodies and party survivors.'),
 ('CurrentlyHiding',['CURRENTLY','HIDING FROM','RESPONSIBILITIES'],'Currently Hiding From Responsibilities Funny Sarcastic','Currently hiding from responsibilities - funny sarcastic quote for procrastinators, students and tired adults.')]
DEV=[('ValSofaPlatz',['DU DARFST','AUF MEINE','SOFASEITE'],'Du Darfst Auf Meine Sofaseite Lustig Valentinstag Paar','Du darfst auf meine Sofaseite - lustiger Spruch zum Valentinstag für Paare, Couch-Fans und echte Romantiker.'),
 ('ValPommesTeilen',['FÜR DICH','TEIL ICH','MEINE POMMES'],'Für Dich Teil Ich Meine Pommes Lustig Valentinstag Liebe','Für dich teil ich meine Pommes - lustiger Spruch zum Valentinstag für verliebte Paare, Freundin und Freund.'),
 ('KaffeeZuerst',['ERST KAFFEE','DANN','REDEN'],'Erst Kaffee Dann Reden Lustiger Spruch Morgenmuffel','Erst Kaffee, dann reden - lustiger Spruch für Morgenmuffel, Kaffee-Fans und Kollegen im Büro.'),
 ('ChefDesSofas',['CHEF','VOM','SOFA'],'Chef Vom Sofa Lustiger Spruch Faulenzer Couch Humor','Chef vom Sofa - lustiger Spruch für Couch-Fans, Faulenzer und alle, die das Wochenende lieben.'),
 ('NurNochFuenfMin',['NUR NOCH','FÜNF','MINUTEN'],'Nur Noch Fünf Minuten Lustiger Spruch Langschläfer','Nur noch fünf Minuten - lustiger Spruch für Langschläfer, Schüler, Studenten und Morgenmuffel.'),
 ('IchMussGarNix',['ICH MUSS','GAR','NIX'],'Ich Muss Gar Nix Lustiger Spruch Rentner Feierabend','Ich muss gar nix - lustiger Spruch für Rentner, Urlauber und alle im wohlverdienten Feierabend.')]
rows=[stack(i,l,EN,'en',t,b) for i,l,t,b in V+S]+[stack(i,l,['.de'],'de',t,b) for i,l,t,b in DEV]
# CANT (neue_familien 2) neue Aktivitaeten, dunkel wie Familie
for lg,L in {'en':['hockey practice','softball','lacrosse','choir practice','orchestra','line dancing','quilting club','archery','rowing practice','roller derby','spin class','boxing class','cheer practice','improv class','art class','tap class'],
             'de':['Schwimmtraining','Kegelabend','Chor','Tennis','Klettern','Häkelkurs','Schwimmkurs','Boxtraining','Malkurs','Theaterprobe','Orchesterprobe','Segeln'],
             'fr':['natation','escrime','randonnée','aquagym','aviron','chant','golf','surf'],
             'it':['nuoto','scherma','arrampicata','canottaggio','vela','canto','golf','surf'],'es':['natación','esgrima','escalada','remo','vela','canto','golf','surf']}.items():
    for x in L: rows+=K.cant(x,lg,'dark')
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
KA=[('de','KarnSchunkelProfi',['SCHUNKEL','PROFI','SEIT JAHREN'],'Schunkel Profi Seit Jahren Lustig Karneval Fasching Narr'),
 ('it','CarneMascheraPronta',['MASCHERA','PRONTA','FESTA INIZIATA'],'Maschera Pronta Festa Iniziata Divertente Carnevale'),('en','CarnGlitterEverywhere',['GLITTER','IS MY','CARDIO'],'Glitter Is My Cardio Funny Carnival Mardi Gras Party'),
 ('en','CarnMaskOnSnacks',['MASK ON','SNACKS','READY'],'Mask On Snacks Ready Funny Carnival Mardi Gras Parade'),
 ('de','KarnJeckSeitGeburt',['JECK','SEIT','GEBURT'],'Jeck Seit Geburt Lustig Karneval Fasching Narr Rosenmontag'),
 ('de','KarnKostuemVergessen',['KOSTÜM','LEIDER','VERGESSEN'],'Kostüm Leider Vergessen Lustig Karneval Fasching Jeck'),
 ('de','KarnNurFuerKamelle',['ICH BIN NUR','WEGEN DER','KAMELLE HIER'],'Ich Bin Nur Wegen Der Kamelle Hier Lustig Karneval Narr'),
 ('de','KarnAlaafHelauEgal',['ALAAF?','HELAU?','HAUPTSACHE PARTY'],'Alaaf Helau Hauptsache Party Lustig Karneval Fasching'),
 ('fr','CarnaConfettiPartout',['DES CONFETTIS','PARTOUT','TOUT LE TEMPS'],'Des Confettis Partout Tout Le Temps Drôle Carnaval Fête'),
 ('it','CarneCoriandoliOvunque',['CORIANDOLI','OVUNQUE','SEMPRE'],'Coriandoli Ovunque Sempre Divertente Carnevale Festa'),
 ('es','CarnaConfetiSiempre',['CONFETI','EN TODAS','PARTES'],'Confeti En Todas Partes Divertido Carnaval Fiesta Desfile')]
for lang,i,l,t in KA:
    s=' '.join(l); s=s[0]+s[1:].lower()
    for sh in ('dark','light'):
        r=stack(i+(' H' if sh=='light' else ''),l,MK[lang],lang,t,t.split(' Lustig')[0].split(' Funny')[0].split(' Drôle')[0].split(' Divertente')[0].split(' Divertido')[0]+' - '+KB2[lang].split('. ')[1],sh)
        r['b2']=KB2[lang]; r['desc']=KDS[lang].format(s=s); rows.append(K.check_row(r))
EXCL={'STACK MeetingEmail','STACK ProfessionalOverthinker','STACK IchMussGarNix'}  # Bestseller-Sprueche bzw. QA (Motiv zu klein)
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
print('TEXTCHK done');print(len(rows),'keep',len(keep),'drop',len(drop),[d['id'] for d in drop if not d['id'].startswith('BDAY')])
os.makedirs('/tmp/kt/lean13',exist_ok=True); K.save(keep,'/tmp/kt/lean13/L13.json')
