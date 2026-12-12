import sys, json, os
sys.path.insert(0,'/tmp/kt/kit'); import lean_kit as K
wdb=[x for l in open('/tmp/kt/wdb.txt').read().splitlines() for x in l.split(' | ') if x]
src=open('/home/claude/pins/mba/tools/mk_lean.py').read()
exec(src[src.index('def stack'):src.index('EN=K.ALL')])
EN=K.ALL
# Valentinstag EN (Uploadschluss 15.12.), eigene Sprueche
V=[('ValDogApproves',['THE DOG','APPROVES','OF YOU'],'The Dog Approves Of You Cute Valentines Day Pet Lover Couple','The dog approves of you - cute Valentines Day quote for dog lovers, pet parents and couples with a furry chaperone.'),
 ('ValCoffeeDate',['MY FAVORITE','COFFEE','DATE'],'My Favorite Coffee Date Cute Valentines Day Couple Cafe','My favorite coffee date - cute Valentines Day quote for coffee loving couples, cozy mornings and cafe dates.'),
 ('ValRoadTripBuddy',['MY FAVORITE','ROAD TRIP','BUDDY'],'My Favorite Road Trip Buddy Cute Valentines Day Travelers','My favorite road trip buddy - cute Valentines Day quote for travel couples, camper fans and adventure partners.'),
 ('ValSockThief',['CERTIFIED','SOCK','THIEF'],'Certified Sock Thief Funny Valentines Day Couple Humor','Certified sock thief - funny Valentines Day quote for couples who share everything, cold feet and cozy nights.')]
V+=[('ValCatLikesYou',['THE CAT','LIKES YOU','TOO'],'The Cat Likes You Too Cute Valentines Day Pet Parents','The cat likes you too - cute Valentines Day quote for cat lovers, pet parents and couples with a fluffy boss at home.')]
S=[('SnoozeChampion',['SNOOZE','BUTTON','CHAMPION'],'Snooze Button Champion Funny Sarcastic Morning Humor','Snooze button champion - funny sarcastic quote for night owls, sleepy students and anyone who hates mornings.'),
 ('NapsAndSnacks',['POWERED BY','NAPS AND','SNACKS'],'Powered By Naps And Snacks Funny Sarcastic Lazy Humor','Powered by naps and snacks - funny sarcastic quote for nap fans, snack lovers, students and tired parents.'),
 ('OutOfOfficeMind',['OUT OF OFFICE','IN MY','MIND'],'Out Of Office In My Mind Funny Sarcastic Work Humor','Out of office in my mind - funny sarcastic quote for coworkers, daydreamers and everyone counting down to the weekend.'),
 ('LeftoverPatience',['RUNNING ON','LEFTOVER','PATIENCE'],'Running On Leftover Patience Funny Sarcastic Parent Humor','Running on leftover patience - funny sarcastic quote for busy parents, teachers, nurses and tired coworkers.'),
 ('ReadTheTerms',['I READ THE','TERMS AND','CONDITIONS'],'I Read The Terms And Conditions Funny Sarcastic Nerd Humor','I read the terms and conditions - funny sarcastic quote for nerds, lawyers, rule followers and detail lovers.')]
DEV=[('ValNervstLiebDich',['DU NERVST','ABER ICH','LIEB DICH'],'Du Nervst Aber Ich Lieb Dich Lustig Valentinstag Paar','Du nervst, aber ich lieb dich - lustiger Spruch zum Valentinstag für ehrliche Paare, Freundin, Freund und Ehepaare.'),
 ('ValMitDirMontags',['MIT DIR','SOGAR','MONTAGS'],'Mit Dir Sogar Montags Lustig Valentinstag Paar Liebe','Mit dir sogar montags - lustiger Spruch zum Valentinstag für verliebte Paare, Freundin, Freund und Ehepaare.'),
 ('ValTeilSchoko',['ICH TEIL','SOGAR MEINE','SCHOKOLADE'],'Ich Teil Sogar Meine Schokolade Lustig Valentinstag Paar','Ich teil sogar meine Schokolade - lustiger Spruch zum Valentinstag für Naschkatzen und verliebte Paare.'),
 ('BinNurZumEssen',['BIN NUR','ZUM ESSEN','HIER'],'Bin Nur Zum Essen Hier Lustiger Spruch Feier Humor','Bin nur zum Essen hier - lustiger Spruch für Familienfeiern, Partys, Buffet-Fans und hungrige Gäste.'),
 ('FastErledigt',['ICH HAB DAS','SCHON FAST','ERLEDIGT'],'Ich Hab Das Schon Fast Erledigt Lustiger Spruch Büro Humor','Ich hab das schon fast erledigt - lustiger Spruch für Kollegen im Büro, Aufschieber und ehrliche Faulpelze.'),
 ('HeuteKeinBock',['HEUTE KEIN BOCK','MORGEN','AUCH NICHT'],'Heute Kein Bock Morgen Auch Nicht Lustiger Spruch Faul','Heute kein Bock, morgen auch nicht - lustiger Spruch für Morgenmuffel, Sofa-Fans und ehrliche Faulpelze.')]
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
KA=[('en','CarnKingCakeQC',['KING CAKE','QUALITY','CONTROL'],'King Cake Quality Control Funny Carnival Mardi Gras Party'),
 ('en','CarnFeathersSequins',['FEATHERS','SEQUINS','NO REGRETS'],'Feathers Sequins No Regrets Funny Carnival Mardi Gras Parade'),
 ('de','KarnGesichtKostuem',['KOSTÜM?','DAS IST','MEIN GESICHT'],'Kostüm Das Ist Mein Gesicht Lustig Karneval Fasching Jeck'),
 ('de','KarnKamelleSammler',['KAMELLE','SAMMLER AUS','LEIDENSCHAFT'],'Kamelle Sammler Aus Leidenschaft Lustig Karneval Zug Narr'),
 ('de','KarnKurzSchunkeln',['NUR NOCH','KURZ','SCHUNKELN'],'Nur Noch Kurz Schunkeln Lustig Karneval Fasching Narren'),
 ('de','KarnKonfettiHerz',['KONFETTI','IM HERZEN','JECK IM KOPF'],'Konfetti Im Herzen Jeck Im Kopf Lustig Karneval Fasching'),
 ('en','CarnBeadCollector',['PROFESSIONAL','BEAD','COLLECTOR'],'Professional Bead Collector Funny Carnival Mardi Gras Parade'),
 ('en','CarnParadeReady',['PARADE','READY SINCE','JANUARY'],'Parade Ready Since January Funny Carnival Mardi Gras Party'),
 ('fr','CarnaDeguiseAdulte',['DÉGUISÉ','EN ADULTE','RESPONSABLE'],'Déguisé En Adulte Responsable Drôle Carnaval Fête Défilé'),
 ('it','CarneOgniScherzo',['A CARNEVALE','OGNI SCHERZO','VALE'],'A Carnevale Ogni Scherzo Vale Divertente Festa Sfilata'),
 ('es','CarnaDisfrazCara',['MI DISFRAZ','ES MI','CARA'],'Mi Disfraz Es Mi Cara Divertido Carnaval Fiesta Desfile')]
for lang,i,l,t in KA:
    s=' '.join(l); s=s[0]+s[1:].lower()
    for sh in ('dark','light'):
        r=stack(i+(' H' if sh=='light' else ''),l,MK[lang],lang,t,t.split(' Lustig')[0].split(' Funny')[0].split(' Drôle')[0].split(' Divertente')[0].split(' Divertido')[0]+' - '+KB2[lang].split('. ')[1],sh)
        r['b2']=KB2[lang]; r['desc']=KDS[lang].format(s=s); rows.append(K.check_row(r))
EXCL={'STACK ReadTheTerms','STACK ValMitDirMontags'}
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
os.makedirs('/tmp/kt/lean12',exist_ok=True); K.save(keep,'/tmp/kt/lean12/L12.json')
