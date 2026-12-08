import sys, json
sys.path.insert(0,'/tmp/kt/kit'); import lean_kit as K
wdb=[x for l in open('/tmp/kt/wdb.txt').read().splitlines() for x in l.split(' | ') if x]
src=open('/home/claude/pins/mba/tools/mk_lean.py').read()
exec(src[src.index('def stack'):src.index('EN=K.ALL')])
EN=K.ALL
def vd(s,who='couples and true romantics'): return s
V=[('ValSnackPartner',['MY FAVORITE','SNACK','PARTNER'],'My Favorite Snack Partner Cute Valentines Day Foodie','My favorite snack partner - cute Valentines Day quote for foodie couples and movie night lovers.'),
 ('ValHoldRemote',['I LET YOU','HOLD THE','REMOTE'],'I Let You Hold The Remote Funny Valentines Day Couple','I let you hold the remote - funny Valentines Day quote for couch potato couples and TV fans.'),
 ('ValWarmSide',['I GIVE YOU','THE WARM','SIDE'],'I Give You The Warm Side Funny Valentines Day Bed Love','I give you the warm side of the bed - funny Valentines Day quote for married couples in winter.'),
 ('ValCoffeeCuddles',['COFFEE FIRST','THEN','CUDDLES'],'Coffee First Then Cuddles Cute Valentines Day Morning','Coffee first, then cuddles - cute Valentines Day quote for coffee lovers and sleepy couples.'),
 ('ValRoadTripDJ',['MY FAVORITE','ROAD TRIP','DJ'],'My Favorite Road Trip DJ Cute Valentines Day Couple Car','My favorite road trip DJ - cute Valentines Day quote for travel couples and music lovers.'),
 ('ValPlantParents',['PLANT PARENTS','IN','LOVE'],'Plant Parents In Love Cute Valentines Day Garden Couple','Plant parents in love - cute Valentines Day quote for plant lovers and gardening couples.'),
 ('ValSpotterLife',['SPOTTER','FOR','LIFE'],'Spotter For Life Funny Valentines Day Gym Couple Workout','Spotter for life - funny Valentines Day quote for gym couples, lifters and workout partners.'),
 ('ValJustSunday',['FEB 14','IS JUST','A SUNDAY'],'Feb 14 Is Just A Sunday Funny Anti Valentines Day Single','Feb 14 is just a Sunday - funny anti Valentines Day quote for singles and sarcastic friends.')]
S=[('OpinionsSnacks',['I HAVE','OPINIONS','AND SNACKS'],'I Have Opinions And Snacks Funny Sarcastic Humor Friends','I have opinions and snacks - funny sarcastic quote for foodies, moms and outspoken friends.'),
 ('LowBatteryStandards',['LOW BATTERY','HIGH','STANDARDS'],'Low Battery High Standards Funny Sarcastic Tired Humor','Low battery, high standards - funny sarcastic quote for tired moms, students and coworkers.'),
 ('ComfortZoneCouch',['MY COMFORT ZONE','IS','THE COUCH'],'My Comfort Zone Is The Couch Funny Sarcastic Homebody','My comfort zone is the couch - funny sarcastic quote for homebodies, introverts and nap lovers.'),
 ('MildlyCaffeinated',['MILDLY','CAFFEINATED','DEEPLY TIRED'],'Mildly Caffeinated Deeply Tired Funny Sarcastic Coffee','Mildly caffeinated, deeply tired - funny sarcastic quote for coffee lovers and busy parents.'),
 ('IgnoringToDo',['CURRENTLY','IGNORING','MY TO DO LIST'],'Currently Ignoring My To Do List Funny Sarcastic Lazy','Currently ignoring my to do list - funny sarcastic quote for procrastinators and lazy weekends.'),
 ('ReadGroupChat',['I WILL READ','THE GROUP CHAT','LATER'],'I Will Read The Group Chat Later Funny Sarcastic Friends','I will read the group chat later - funny sarcastic quote for introverts and busy best friends.')]
DEV=[('ValDeckeKlauen',['DU DARFST','MEINE DECKE','KLAUEN'],'Du Darfst Meine Decke Klauen Lustig Valentinstag Paar','Du darfst meine Decke klauen - lustiger Spruch zum Valentinstag für Ehepaare und Kuschel-Fans.'),
 ('ValVersofat',['VERLIEBT','VERLOBT','VERSOFAT'],'Verliebt Verlobt Versofat Lustig Valentinstag Paar Sofa','Verliebt, verlobt, versofat - lustiger Spruch zum Valentinstag für Paare und Sofa-Liebhaber.'),
 ('ValLieblingsmensch',['DU BIST','MEIN LIEBSTER','MENSCH'],'Du Bist Mein Liebster Mensch Süß Valentinstag Paar Liebe','Du bist mein liebster Mensch - süßer Spruch zum Valentinstag für Paare, Mann und Frau.'),
 ('Energiesparmodus',['ICH BIN','IM','ENERGIESPARMODUS'],'Ich Bin Im Energiesparmodus Lustiger Spruch Faul Müde','Ich bin im Energiesparmodus - lustiger Spruch für Morgenmuffel, Sofa-Fans und müde Kollegen.'),
 ('ZuMuedeAusreden',['ZU MÜDE','FÜR','AUSREDEN'],'Zu Müde Für Ausreden Lustiger Spruch Humor Kollegen Büro','Zu müde für Ausreden - lustiger Spruch für Morgenmuffel, Kollegen und ehrliche Freunde.'),
 ('MeinSofaRuft',['MEIN','SOFA','RUFT'],'Mein Sofa Ruft Lustiger Spruch Feierabend Faul Humor','Mein Sofa ruft - lustiger Spruch für Feierabend-Fans, Couch-Liebhaber und müde Kollegen.')]
rows=[stack(i,l,EN,'en',t,b) for i,l,t,b in V+S]+[stack(i,l,['.de'],'de',t,b) for i,l,t,b in DEV]
# KARNEVAL (saisonplan_2027 Punkt 1, Upload ab 07.12.): eigene Sprueche, hell + dunkel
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
KA=[('de','KarnKostuemVergessenEgal',['KOSTÜM','VERGESSEN','EGAL'],'Kostüm Vergessen Egal Lustig Karneval Fasching Jeck Narr'),
 ('de','KarnHelauHallo',['HELAU','IST MEIN','HALLO'],'Helau Ist Mein Hallo Lustig Karneval Fasching Narren'),
 ('de','KarnJeckSeitGeburt',['JECK','SEIT','GEBURT'],'Jeck Seit Geburt Lustig Karneval Fasching Köln Narr'),
 ('de','KarnKamelleJaeger',['KAMELLE','JÄGER','IM EINSATZ'],'Kamelle Jäger Im Einsatz Lustig Karneval Rosenmontag Zug'),
 ('de','KarnNurWegenZug',['ICH BIN','NUR WEGEN','DEM ZUG HIER'],'Ich Bin Nur Wegen Dem Zug Hier Lustig Karneval Fasching'),
 ('de','KarnOhneKostuemzwang',['FASCHING','OHNE','KOSTÜMZWANG'],'Fasching Ohne Kostümzwang Lustig Karneval Faul Narren'),
 ('en','CarnConfettiKit',['CONFETTI','EMERGENCY','KIT'],'Confetti Emergency Kit Funny Carnival Mardi Gras Party'),
 ('en','CarnParadeReady',['PARADE','READY','SINCE 9AM'],'Parade Ready Since 9am Funny Carnival Mardi Gras Party'),
 ('fr','CarnaTeam2027',['TEAM','CARNAVAL','2027'],'Team Carnaval 2027 Drôle Fête Déguisée Défilé Humour'),
 ('it','CarneCoriandoliOvunque',['CORIANDOLI','OVUNQUE','SEMPRE'],'Coriandoli Ovunque Sempre Carnevale Divertente Festa'),
 ('es','CarnaDisfrazPendiente',['DISFRAZ','PENDIENTE','DE DECIDIR'],'Disfraz Pendiente De Decidir Divertido Carnaval Fiesta')]
for lang,i,l,t in KA:
    s=' '.join(l); s=s[0]+s[1:].lower()
    for sh in ('dark','light'):
        r=stack(i+(' H' if sh=='light' else ''),l,MK[lang],lang if lang!='en' else 'en',t,t.split(' Lustig')[0].split(' Funny')[0].split(' Drôle')[0]+' - '+KB2[lang].split('. ')[1],sh)
        r['b2']=KB2[lang]; r['desc']=KDS[lang].format(s=s); rows.append(K.check_row(r))
keep,drop=K.dedupe(rows,wdb); ids=[r['id'] for r in keep]; assert len(ids)==len(set(ids))
txt={K.norm(x) for x in wdb}
for r in keep:
    s=K.norm(' '.join(p[0] for p in r['params']['lines']))
    if s in txt: print('TEXTDUP',r['id'])
print(len(rows),'keep',len(keep),'drop',[d['id'] for d in drop])
import os; os.makedirs('/tmp/kt/lean8',exist_ok=True); K.save(keep,'/tmp/kt/lean8/L8.json')
