import sys, json, os, re
sys.path.insert(0,'/tmp/kt/kit'); import lean_kit as K
wdb=[x for l in open('/tmp/kt/wdb.txt').read().splitlines() for x in l.split(' | ') if x]
src=open('/home/claude/pins/mba/tools/mk_lean.py').read()
exec(src[src.index('def stack'):src.index('EN=K.ALL')])
EN=K.ALL
# Sarkasmus EN (eigene Sprueche, alle 6 Maerkte, dunkel)
S=[('PlantsGoodListener',['MY PLANTS','THINK I AM A','GOOD LISTENER'],'My Plants Think I Am A Good Listener Funny Plant Humor','My plants think I am a good listener - funny sarcastic quote for plant moms, plant dads and houseplant collectors.'),
 ('RecipeOneClove',['RECIPE SAYS','ONE CLOVE','I SAY TEN'],'Recipe Says One Clove I Say Ten Funny Garlic Cooking Humor','Recipe says one clove, I say ten - funny sarcastic quote for home cooks, foodies and garlic lovers.'),
 ('InstructionsAfterwards',['I READ THE','INSTRUCTIONS','AFTERWARDS'],'I Read The Instructions Afterwards Funny Sarcastic DIY','I read the instructions afterwards - funny sarcastic quote for DIY fans, handymen, dads and furniture builders.'),
 ('SurvivedReplyAll',['I SURVIVED','ANOTHER','REPLY ALL'],'I Survived Another Reply All Funny Office Email Humor','I survived another reply all - funny sarcastic quote for coworkers, office workers and inbox survivors.'),
 ('DogTalkHours',['WILL TALK','ABOUT MY DOG','FOR HOURS'],'Will Talk About My Dog For Hours Funny Pet Owner Humor','Will talk about my dog for hours - funny quote for dog moms, dog dads and proud pet owners everywhere.'),
 ('DoNotDisturbGarden',['DO NOT DISTURB','I AM','GARDENING'],'Do Not Disturb I Am Gardening Funny Gardener Humor','Do not disturb, I am gardening - funny quote for gardeners, plant lovers and backyard growers.')]
DEV=[('AnleitungNachher',['ANLEITUNG','LESE ICH','NACHHER'],'Anleitung Lese Ich Nachher Lustiger Spruch Heimwerker','Anleitung lese ich nachher - lustiger Spruch für Heimwerker, Bastler, Papa und Möbel-Aufbauer.'),
 ('KnoblauchGefuehl',['KNOBLAUCH','NACH','GEFÜHL'],'Knoblauch Nach Gefühl Lustiger Spruch Kochen Hobbykoch','Knoblauch nach Gefühl - lustiger Spruch für Hobbyköche, Grillmeister und alle, die gern kochen.'),
 ('PflanzenHoerenZu',['MEINE PFLANZEN','HÖREN','MIR ZU'],'Meine Pflanzen Hören Mir Zu Lustiger Spruch Pflanzenliebe','Meine Pflanzen hören mir zu - lustiger Spruch für Pflanzenfreunde, Gärtner und Zimmerpflanzen-Sammler.'),
 ('AntwortAnAlle',['ANTWORT','AN ALLE','ÜBERLEBT'],'Antwort An Alle Überlebt Lustiger Spruch Büro Kollegen','Antwort an alle überlebt - lustiger Spruch für Kollegen, Büro-Alltag, Chefs und E-Mail-Geplagte.'),
 ('ParkenKeinSport',['EINPARKEN','IST NICHT','MEIN SPORT'],'Einparken Ist Nicht Mein Sport Lustiger Spruch Autofahrer','Einparken ist nicht mein Sport - lustiger Spruch für Autofahrer, Fahranfänger und alle mit Humor.')]
rows=[stack(i,l,EN,'en',t,b) for i,l,t,b in S]+[stack(i,l,['.de'],'de',t,b) for i,l,t,b in DEV]
# CANT (neue_familien 2) neue Aktivitaeten, dunkel
for lg,L in {'en':['band practice','volleyball','swim meet','bowling league','trivia night','dance class','pottery class','soccer practice','baseball practice','karate','robotics club','chess club','scout meeting','bible study'][:13],
             'de':['Handball','Volleyball','Reiten','Yoga','Töpferkurs','Bandprobe','Tanzkurs','Turnen','Judo'],
             'fr':['handball','tennis','judo','danse','équitation','foot','volley'],
             'it':['calcetto','pallavolo','danza','equitazione','yoga','tennis'],'es':['pádel','fútbol','baile','yoga','equitación','tenis']}.items():
    for x in L: rows+=K.cant(x,lg,'dark')
# KARNEVAL (saisonplan_2027 Punkt 1), eigene Sprueche, hell + dunkel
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
KA=[('de','KarnPappnasePflicht',['PAPPNASE','IST','PFLICHT'],'Pappnase Ist Pflicht Lustig Karneval Fasching Jeck Narr'),
 ('de','KarnAlsMontagVerkleidet',['ICH BIN','ALS MONTAG','VERKLEIDET'],'Ich Bin Als Montag Verkleidet Lustig Karneval Kostüm'),
 ('de','KarnNarrInZivil',['HEUTE','NARR','IN ZIVIL'],'Heute Narr In Zivil Lustig Karneval Fasching Kostüm Jeck'),
 ('de','KarnFuenfTageAusnahme',['FÜNF TAGE','AUSNAHME','ZUSTAND'],'Fünf Tage Ausnahmezustand Lustig Karneval Fasching Jeck'),
 ('de','KarnJeckGanzesJahr',['JECK','IM HERZEN','DAS GANZE JAHR'],'Jeck Im Herzen Das Ganze Jahr Lustig Karneval Fasching'),
 ('de','KarnKamelleObst',['KAMELLE','IST AUCH','OBST'],'Kamelle Ist Auch Obst Lustig Karneval Fasching Narr Jeck'),
 ('en','CarnConfettiPockets',['CONFETTI','IN MY','POCKETS'],'Confetti In My Pockets Funny Carnival Mardi Gras Party'),
 ('en','CarnFeathersFirst',['FEATHERS','FIRST','QUESTIONS LATER'],'Feathers First Questions Later Funny Carnival Mardi Gras'),
 ('fr','CarnaRoiConfettis',['ROI','DES','CONFETTIS'],'Roi Des Confettis Drôle Carnaval Fête Déguisement Défilé'),
 ('it','CarneReCoriandoli',['RE','DEI','CORIANDOLI'],'Re Dei Coriandoli Divertente Carnevale Festa Maschera'),
 ('es','CarnaReyConfeti',['REY','DEL','CONFETI'],'Rey Del Confeti Divertido Carnaval Fiesta Disfraz Desfile')]
for lang,i,l,t in KA:
    s=' '.join(l); s=s[0]+s[1:].lower()
    for sh in ('dark','light'):
        r=stack(i+(' H' if sh=='light' else ''),l,MK[lang],lang,t,t.split(' Lustig')[0].split(' Funny')[0].split(' Drôle')[0].split(' Divertente')[0].split(' Divertido')[0]+' - '+KB2[lang].split('. ')[1],sh)
        r['b2']=KB2[lang]; r['desc']=KDS[lang].format(s=s); rows.append(K.check_row(r))
# MINIMAL WORD (entscheidungen_2026-11-10 (1)), eigene kurze Phrasen, hell + dunkel
ME=[('PlantPerson','plant person','Plant Person Minimal Aesthetic Word Houseplant Lover','plant moms, plant dads and houseplant lovers'),
 ('TeaPerson','tea person','Tea Person Minimal Aesthetic Word Cozy Mornings','tea lovers, cozy mornings and slow afternoons'),
 ('BookPerson','book person','Book Person Minimal Aesthetic Word Bookish Reader','readers, bookworms and book club friends'),
 ('NightOwl','night owl','Night Owl Minimal Aesthetic Word Late Sleeper','night owls, late readers and creative minds'),
 ('CertifiedHomebody','certified homebody','Certified Homebody Minimal Aesthetic Word Cozy','homebodies, introverts and cozy weekend lovers'),
 ('SoftLife','soft life','Soft Life Minimal Aesthetic Word Calm Self Care','self care, calm days and gentle living'),
 ('CozySeason','cozy season','Cozy Season Minimal Aesthetic Word Autumn Winter','autumn and winter lovers, sweater weather and hygge'),
 ('GoldenHour','golden hour','Golden Hour Minimal Aesthetic Word Sunset Lover','sunset chasers, photographers and summer evenings'),
 ('LakeDays','lake days','Lake Days Minimal Aesthetic Word Summer Cabin','lake lovers, cabin weekends and summer days'),
 ('BeachBrain','beach brain','Beach Brain Minimal Aesthetic Word Summer Ocean','beach lovers, surfers and vacation mode'),
 ('MountainMind','mountain mind','Mountain Mind Minimal Aesthetic Word Hiker Nature','hikers, climbers and mountain lovers'),
 ('StayCurious','stay curious','Stay Curious Minimal Aesthetic Word Learner','curious minds, students, teachers and explorers'),
 ('WorkInProgress','work in progress','Work In Progress Minimal Aesthetic Word Growth','personal growth, new beginnings and self improvement'),
 ('LessButBetter','less but better','Less But Better Minimal Aesthetic Word Simple','minimalists, designers and simple living'),
 ('SmallJoys','small joys','Small Joys Minimal Aesthetic Word Gratitude','gratitude, mindful living and everyday happiness'),
 ('LittleWins','little wins','Little Wins Minimal Aesthetic Word Motivation','motivation, progress and celebrating every step'),
 ('HopelessRomantic','hopeless romantic','Hopeless Romantic Minimal Aesthetic Word Love','romantics, love letters and dreamy hearts'),
 ('SnowDayPerson','snow day person','Snow Day Person Minimal Aesthetic Word Winter','winter lovers, snow days and cozy nights'),
 ('ColdHandsWarmHeart','cold hands warm heart','Cold Hands Warm Heart Minimal Aesthetic Word Winter','winter lovers, kind souls and chilly days'),
 ('OutdoorsyEnough','outdoorsy enough','Outdoorsy Enough Minimal Aesthetic Word Nature','casual hikers, campers and picnic lovers')]
MD=[('Feierabend','feierabend','Feierabend Minimalistisch Wort Ästhetik Lustig','Kollegen, Feierabend-Fans und Wochenend-Liebhaber'),
 ('Kaffeemensch','kaffeemensch','Kaffeemensch Minimalistisch Wort Ästhetik Kaffee','Kaffee-Fans und Morgenmuffel'),
 ('Sonntagskind','sonntagskind','Sonntagskind Minimalistisch Wort Ästhetik','Sonntagskinder und Genießer'),
 ('Fernweh','fernweh','Fernweh Minimalistisch Wort Ästhetik Reisen','Reisende, Weltenbummler und Urlaubsliebhaber'),
 ('Gemuetlich','gemütlich','Gemütlich Minimalistisch Wort Ästhetik Hygge','gemütliche Abende, Couch-Fans und Hygge-Liebhaber'),
 ('Laeuft','läuft','Läuft Minimalistisch Wort Ästhetik Lustig Jugend','Jugendliche, Kollegen und alle mit Humor'),
 ('PasstScho','passt scho','Passt Scho Minimalistisch Wort Bayern Ästhetik','Bayern, Franken und alle Gelassenen')]
for k,w,t,kw in ME: rows+=K.minimal(k,w,t,kw,'en',('light','dark'))
for k,w,t,kw in MD: rows+=K.minimal(k,w,t,kw,'de',('light','dark'))
EXCL={'CozySeason','LakeDays','HopelessRomantic','Feierabend',  # Text schon in Wort_Datenbank
 'OutdoorsyEnough','SnowDayPerson','LittleWins','MountainMind'}  # Tageslimit 4800
rows=[r for r in rows if not (r['id'].startswith('MIN ') and r['id'].split()[1] in EXCL)]
keep,drop=K.dedupe(rows,wdb); ids=[r['id'] for r in keep]; assert len(ids)==len(set(ids))
txt={K.norm(x) for x in wdb}
for r in keep:
    if r['style']=='stack': s=K.norm(' '.join(p[0] for p in r['params']['lines']))
    elif r['style']=='minimal': s=K.norm(r['params']['words'][0])
    else: continue
    if s in txt: print('TEXTDUP',r['id'])
for r in keep:
    assert len(r['desc'])>=75 and len(r['title'])<=60, r['id']
    assert not re.search(r'gift|geschenk|cadeau|regalo',r['title']+r['b1']+r['b2']+r['desc'],re.I), r['id']
print(len(rows),'keep',len(keep),'drop',[d['id'] for d in drop])
os.makedirs('/tmp/kt/lean14',exist_ok=True); K.save(keep,'/tmp/kt/lean14/L14.json')
