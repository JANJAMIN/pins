# 01.01.2027: Lean MBAQ stack - (A) trend_2027-01-01 (TOP-3 Handball/Pancake Day/Analog H+D, Rest 1 Variante), (C) kombinatorik_matrix (Luecken),
# (D) valentin_2027 (Anti-Valentin + Haustier + Dance Partner), (E) Karneval saisonplan (bis 15.01.), (F) Sarkasmus EN/DE, (G) Minimal EN. Basis mk_lean_1231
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
# (A) TREND trend_2027-01-01 - TOP-3 H+D
TR=[('de','TrendLebeFuerHandball',['ICH LEBE','FÜR','HANDBALL'],'Ich Lebe Für Handball Lustiger Spruch Verein Fan Januar','Ich lebe für Handball'),
 ('de','TrendHandballMamaHerz',['HANDBALL','MAMA','MIT HERZ'],'Handball Mama Mit Herz Lustig Verein Mutter Fan','Handball-Mama mit Herz'),
 ('de','TrendStolzerHandballPapa',['STOLZER','HANDBALL','PAPA'],'Stolzer Handball Papa Lustig Verein Vater Fan','Stolzer Handball-Papa'),
 ('de','TrendJanuarHandball',['MEIN JANUAR','GEHÖRT DEM','HANDBALL'],'Mein Januar Gehört Dem Handball Lustig Fan Turnier','Mein Januar gehört dem Handball'),
 ('fr','TrendFierPapaHandball',['FIER PAPA','DU','HANDBALL'],'Fier Papa Du Handball Drôle Club Sport Père Fan','Fier papa du handball'),
 ('it','TrendAmoPallamano',['AMO','LA','PALLAMANO'],'Amo La Pallamano Divertente Sport Squadra Tifoso','Amo la pallamano'),
 ('es','TrendMamaBalonmano',['ORGULLOSA','MAMÁ DE','BALONMANO'],'Orgullosa Mamá De Balonmano Divertido Club Madre','Orgullosa mamá de balonmano'),
 ('enus','TrendPancakeChampion',['PANCAKE','DAY','CHAMPION'],'Pancake Day Champion Funny Shrove Tuesday Food Humor','Pancake day champion'),
 ('enus','TrendFlipForPancakes',['WILL FLIP','FOR','PANCAKES'],'Will Flip For Pancakes Funny Breakfast Foodie Humor','Will flip for pancakes'),
 ('de','TrendPfannkuchenGluecklich',['PFANNKUCHEN','MACHEN','GLÜCKLICH'],'Pfannkuchen Machen Glücklich Lustig Frühstück Genießer','Pfannkuchen machen glücklich'),
 ('en','TrendAnalogSoul',['ANALOG SOUL','IN A DIGITAL','WORLD'],'Analog Soul In A Digital World Retro Vinyl Nostalgia','Analog soul in a digital world'),
 ('enus','TrendHardCopyPerson',['HARD','COPY','PERSON'],'Hard Copy Person Funny Retro Paper Books Nostalgia','Hard copy person'),
 ('enus','TrendOfflineHappyPlace',['OFFLINE IS','MY HAPPY','PLACE'],'Offline Is My Happy Place Funny Digital Detox Humor','Offline is my happy place'),
 ('de','TrendLieberAnalog',['ICH BIN','LIEBER','ANALOG'],'Ich Bin Lieber Analog Lustig Retro Nostalgie Spruch','Ich bin lieber analog'),
 ('fr','TrendTeamAnalogique',['TOUJOURS','TEAM','ANALOGIQUE'],'Toujours Team Analogique Drôle Rétro Vinyle Nostalgie','Toujours team analogique'),
 ('it','TrendAnimaAnalogica',["HO UN'ANIMA",'TUTTA','ANALOGICA'],'Ho Un Anima Tutta Analogica Divertente Retrò Vinile',"Ho un'anima tutta analogica"),
 ('es','TrendAlmaAnalogica',['TENGO UN','ALMA','ANALÓGICA'],'Tengo Un Alma Analógica Divertido Retro Vinilo','Tengo un alma analógica')]
for lang,i,l,t,s in TR: rows+=mk(lang,i,l,t,s,grp='trend')
TR2=[('de','TrendHandyAusLebenAn',['HANDY AUS','LEBEN','AN'],'Handy Aus Leben An Lustiger Spruch Neujahr Vorsatz','Handy aus, Leben an','dark'),
 ('enus','TrendPhoneDownLifeUp',['PHONE DOWN','LIFE','UP'],'Phone Down Life Up Funny Digital Detox New Year','Phone down, life up','dark'),
 ('de','TrendVorsatzStressNoe',['MEIN VORSATZ:','STRESS?','NÖ.'],'Mein Vorsatz Stress Nö Lustiger Spruch Neujahr Büro','Mein Vorsatz: Stress? Nö.','dark'),
 ('enus','TrendMoreSourBetter',['THE MORE SOUR','THE','BETTER'],'The More Sour The Better Funny Candy Snack Humor','The more sour the better','light'),
 ('enus','TrendHydrationHobby',['HYDRATION','IS MY','HOBBY'],'Hydration Is My Hobby Funny Water Wellness Humor','Hydration is my hobby','light'),
 ('enus','TrendMossEnjoyer',['PROFESSIONAL','MOSS','ENJOYER'],'Professional Moss Enjoyer Funny Nature Forest Humor','Professional moss enjoyer','dark'),
 ('enus','TrendCrazySwanLady',['CRAZY','SWAN','LADY'],'Crazy Swan Lady Funny Bird Lover Women Humor','Crazy swan lady','light'),
 ('enus','TrendPlaidPersonality',['MY PERSONALITY','IS','PLAID'],'My Personality Is Plaid Funny Tartan Cozy Humor','My personality is plaid','dark'),
 ('enus','TrendDetoursStories',['DETOURS MAKE','THE BEST','STORIES'],'Detours Make The Best Stories Road Trip Travel Humor','Detours make the best stories','dark'),
 ('enus','TrendBlacksmithTraining',['BLACKSMITH','IN','TRAINING'],'Blacksmith In Training Funny Forge Metal Craft Humor','Blacksmith in training','dark'),
 ('de','TrendNurNochEinSteinchen',['NUR NOCH','EIN','STEINCHEN'],'Nur Noch Ein Steinchen Lustig Diamond Painting Hobby','Nur noch ein Steinchen','dark'),
 ('enus','TrendEdgePieceFinder',['PROFESSIONAL','EDGE PIECE','FINDER'],'Professional Edge Piece Finder Funny Jigsaw Humor','Professional edge piece finder','light'),
 ('enus','TrendPopcornFoodGroup',['POPCORN IS','A FOOD','GROUP'],'Popcorn Is A Food Group Funny Movie Night Snack','Popcorn is a food group','light'),
 ('fr','TrendCroissantBeurre',['TEAM','CROISSANT','AU BEURRE'],'Team Croissant Au Beurre Drôle Gourmand Boulangerie','Team croissant au beurre','light'),
 ('enus','TrendPeanutButterLove',['PEANUT BUTTER','IS MY LOVE','LANGUAGE'],'Peanut Butter Is My Love Language Funny Snack Humor','Peanut butter is my love language','light'),
 ('enus','TrendSquirrelWhisperer',['CERTIFIED','SQUIRREL','WHISPERER'],'Certified Squirrel Whisperer Funny Backyard Animal','Certified squirrel whisperer','dark'),
 ('enus','TrendBirdCounter',['BACKYARD','BIRD','COUNTER'],'Backyard Bird Counter Funny Birding Winter Nature','Backyard bird counter','dark'),
 ('enus','TrendNoHurryThanks',['IN NO','HURRY','THANKS'],'In No Hurry Thanks Funny Slow Living Calm Humor','In no hurry, thanks','light'),
 ('es','TrendSinPrisaGracias',['SIN','PRISA','GRACIAS'],'Sin Prisa Gracias Divertido Vida Tranquila Humor','Sin prisa, gracias','light'),
 ('enus','TrendGrownUpGaming',['GROWN UP','STILL','GAMING'],'Grown Up Still Gaming Funny Retro Arcade Gamer Humor','Grown up, still gaming','dark')]
for lang,i,l,t,s,sh in TR2: rows+=mk(lang,i,l,t,s,(sh,),grp='trend')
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
# (D) VALENTIN 2027 (bis 20.01.)
AB='Funny anti Valentines Day humor for singles, pet lovers, foodies and best friends - for February 14, girls night and every lazy weekend.'
AD='{s}. Bold funny typography with a highlight bar. A witty anti Valentines statement for happy singles, best friends, pet parents and snack lovers.'
AV=[('en','ValSingleThriving',['SINGLE','AND','THRIVING'],'Single And Thriving Funny Anti Valentines Day Humor','Single and thriving'),
 ('en','ValValentineCoffee',['MY VALENTINE','IS','COFFEE'],'My Valentine Is Coffee Funny Anti Valentines Caffeine','My Valentine is coffee'),
 ('en','ValValentineMyDog',['MY VALENTINE','IS MY','DOG'],'My Valentine Is My Dog Funny Dog Mom Dad Humor','My Valentine is my dog'),
 ('enus','ValBestiesBeforeCupid',['BESTIES','BEFORE','CUPID'],'Besties Before Cupid Funny Galentines Best Friends Girls','Besties before Cupid'),
 ('enus','ValDancePartner',['MY FAVORITE','DANCE','PARTNER'],'My Favorite Dance Partner Couple Matching Dancing','My favorite dance partner')]
for lang,i,l,t,s in AV: rows+=mk(lang,i,l,t,s,brand='Sarcastic Saying Studio' if lang.startswith('en') else None,b2=AB if 'Dance' not in i else 'Cute dance typography for couples who love salsa, swing, ballroom and kitchen dancing - matching outfits for Valentines Day and date night.',desc=AD if 'Dance' not in i else '{s}. Bold typography for dancing couples. A sweet matching statement for Valentines Day, anniversaries, dance class and date night.',grp='valentin')
VB={'de':'Lustiger Anti-Valentinstag-Humor für Hundeliebhaber, Katzenfans und glückliche Singles - für den 14. Februar und jeden Tag.',
    'fr':'Humour anti Saint-Valentin pour les amoureux des chiens et des chats et les célibataires heureux - pour le 14 février et tous les jours.',
    'es':'Humor anti San Valentín para amantes de perros y gatos y solteros felices - para el 14 de febrero y cada día.'}
VD={'de':'{s}. Kräftige lustige Typo mit Balken. Ein witziges Statement zum Valentinstag für Hundemamas, Hundepapas, Katzenfans und glückliche Singles.',
    'fr':'{s}. Typographie drôle et audacieuse avec une barre de couleur. Une phrase pleine d humour pour la Saint-Valentin et les fans d animaux.',
    'es':'{s}. Tipografía divertida y llamativa con barra de color. Una frase con humor para San Valentín y todos los amantes de los animales.'}
for lang,i,l,t,s in [('de','ValHundMeinValentin',['MEIN HUND','IST MEIN','VALENTIN'],'Mein Hund Ist Mein Valentin Lustig Hundemama Hundepapa','Mein Hund ist mein Valentin'),
 ('fr','ValChatMonValentin',['MON CHAT','EST MON','VALENTIN'],'Mon Chat Est Mon Valentin Drôle Saint Valentin Chat','Mon chat est mon valentin'),
 ('es','ValSanValentinPerro',['SAN VALENTÍN?','TENGO','PERRO'],'San Valentín Tengo Perro Divertido Perros Humor','San Valentín? Tengo perro')]:
    rows+=mk(lang,i,l,t,s,b2=VB[lang],desc=VD[lang],grp='valentin')
# (E) KARNEVAL saisonplan_2027 (bis 15.01.)
KB={'de':'Bunte Karnevals-Typo für Jecken, Narren und Fastnachter - für Rosenmontag, Weiberfastnacht, Umzug und Sitzung.',
    'en':'Bold carnival typography for parade lovers, costume fans and party people - for Mardi Gras, carnival season and every parade.',
    'fr':'Typographie festive pour les fans du carnaval, des défilés et des déguisements - pour Mardi gras et toute la saison.',
    'it':'Tipografia festosa per chi ama il Carnevale, le sfilate e i costumi - per Martedì Grasso e tutta la stagione.',
    'es':'Tipografía festiva para amantes del carnaval, las comparsas y los disfraces - para el martes de carnaval y toda la temporada.'}
KD={'de':'{s}. Kräftige lustige Typo für die fünfte Jahreszeit. Für Karneval, Fasching, Fastnacht, Umzug, Kostümparty und jede Sitzung.',
    'en':'{s}. Bold funny typography for carnival season. Great for Mardi Gras, parades, costume parties and every festival weekend.',
    'fr':'{s}. Typographie drôle et festive pour la saison du carnaval. Pour les défilés, les fêtes déguisées et Mardi gras.',
    'it':'{s}. Tipografia divertente e festosa per la stagione del Carnevale. Per sfilate, feste in maschera e Martedì Grasso.',
    'es':'{s}. Tipografía divertida y festiva para la temporada de carnaval. Para desfiles, comparsas, fiestas de disfraces y más.'}
KA=[('de','KarnLieblingswortAlaaf',['MEIN','LIEBLINGSWORT:','ALAAF'],'Mein Lieblingswort Alaaf Lustig Karneval Köln Jeck','Mein Lieblingswort: Alaaf'),
 ('de','KarnKamelleKalorien',['KAMELLE','STATT','KALORIEN'],'Kamelle Statt Kalorien Lustig Karneval Fasching Umzug','Kamelle statt Kalorien'),
 ('de','KarnKonfettiImHerzen',['KONFETTI','IM','HERZEN'],'Konfetti Im Herzen Lustig Karneval Fasching Jeck','Konfetti im Herzen'),
 ('de','KarnZugVerpasst',['ZUG VERPASST','PARTY','NICHT'],'Zug Verpasst Party Nicht Lustig Karneval Umzug Jeck','Zug verpasst, Party nicht'),
 ('de','KarnSchunkelnBisMorgen',['SCHUNKELN','BIS ZUM','MORGEN'],'Schunkeln Bis Zum Morgen Lustig Karneval Fasching Party','Schunkeln bis zum Morgen'),
 ('de','KarnNarrenfreiheit',['HEUTE GILT','NARREN','FREIHEIT'],'Heute Gilt Narrenfreiheit Lustig Karneval Fastnacht','Heute gilt Narrenfreiheit'),
 ('de','KarnJeckAberHerzlich',['JECK','ABER','HERZLICH'],'Jeck Aber Herzlich Lustig Karneval Köln Rheinland','Jeck, aber herzlich'),
 ('de','KarnKostuemPflicht',['KOSTÜM','IST','PFLICHT'],'Kostüm Ist Pflicht Lustig Karneval Fasching Verkleidung','Kostüm ist Pflicht'),
 ('enus','CarnParadeSeason',['PARADE','SEASON','IS HERE'],'Parade Season Is Here Funny Carnival Mardi Gras Party','Parade season is here'),
 ('enus','CarnGlitterBeadsMe',['GLITTER','BEADS','AND ME'],'Glitter Beads And Me Funny Carnival Mardi Gras Party','Glitter, beads and me'),
 ('enus','CarnMasksOnWorriesOff',['MASKS ON','WORRIES','OFF'],'Masks On Worries Off Funny Carnival Mardi Gras Party','Masks on, worries off'),
 ('fr','CarnaCarnavalCoeur',['LE CARNAVAL','DANS LE','CŒUR'],'Le Carnaval Dans Le Cœur Drôle Défilé Déguisement Fête','Le carnaval dans le cœur'),
 ('it','CarneScherzoVale',['A CARNEVALE','OGNI SCHERZO','VALE'],'A Carnevale Ogni Scherzo Vale Divertente Maschera Festa','A Carnevale ogni scherzo vale'),
 ('es','CarnaCarnavalMiVida',['EL CARNAVAL','ES MI','VIDA'],'El Carnaval Es Mi Vida Divertido Comparsa Disfraz Fiesta','El carnaval es mi vida')]
for lang,i,l,t,s in KA:
    L=lang if lang!='enus' else 'en'
    rows+=mk(lang,i,l,t,s,b2=KB[L],desc=KD[L],grp='karneval')
# (F) SARKASMUS EN (alle 6, dunkel) + DE (dunkel)
SA=[('en','NewYearSameSarcasm',['NEW YEAR','SAME','SARCASM'],'New Year Same Sarcasm Funny Sarcastic January Humor','New year, same sarcasm'),
 ('en','AvoidingEmails',['CURRENTLY','AVOIDING','EMAILS'],'Currently Avoiding Emails Funny Office Coworker Humor','Currently avoiding emails'),
 ('en','ThinkingAboutSnacks',['SORRY I WAS','THINKING ABOUT','SNACKS'],'Sorry I Was Thinking About Snacks Funny Foodie Humor','Sorry, I was thinking about snacks'),
 ('en','MentallyOnABeach',['MENTALLY','ON A','BEACH'],'Mentally On A Beach Funny Winter Vacation Office Humor','Mentally on a beach'),
 ('en','SarcasmSweatpants',['FLUENT IN','SWEATPANTS AND','SARCASM'],'Fluent In Sarcasm And Sweatpants Funny Lazy Humor','Fluent in sweatpants and sarcasm'),
 ('en','SnoozeProfessional',['PROFESSIONAL','SNOOZE BUTTON','PRESSER'],'Professional Snooze Button Presser Funny Morning Humor','Professional snooze button presser'),
 ('en','DecafMistake',['DECAF WAS','A MISTAKE','TODAY'],'Decaf Was A Mistake Today Funny Coffee Sarcastic Humor','Decaf was a mistake today'),
 ('en','SmallTalkAllergy',['ALLERGIC TO','SMALL','TALK'],'Allergic To Small Talk Funny Introvert Sarcastic Humor','Allergic to small talk'),
 ('en','OnMyLastNerve',['YOU ARE ON','MY LAST','NERVE'],'You Are On My Last Nerve Funny Sarcastic Sassy Humor','You are on my last nerve'),
 ('de','NichtFaulSparmodus',['NICHT FAUL','NUR IM','SPARMODUS'],'Nicht Faul Nur Im Sparmodus Lustiger Spruch Büro Humor','Nicht faul, nur im Sparmodus'),
 ('de','HeuteKeineLust',['HEUTE LEIDER','KEINE','LUST'],'Heute Leider Keine Lust Lustiger Spruch Morgenmuffel','Heute leider keine Lust'),
 ('de','UrlaubVomJanuar',['ICH BRAUCH','URLAUB VOM','JANUAR'],'Ich Brauch Urlaub Vom Januar Lustiger Spruch Winter','Ich brauch Urlaub vom Januar')]
for lang,i,l,t,s in SA: rows+=mk(lang,i,l,t,s,('dark',),grp='sarkasmus')
# (G) MINIMAL WORD EN (H+D, dunkel ohne Tasse)
ME=[('Kindhearted','kindhearted','Kindhearted Minimal Aesthetic Word Kind Gentle','kind souls, caring friends and gentle hearts'),
 ('Newchapter','new chapter','New Chapter Minimal Aesthetic January Positive','new beginnings, fresh pages and hopeful minds'),
 ('Stillwaters','still waters','Still Waters Minimal Aesthetic Calm Quiet Nature','calm souls, quiet lakes and peaceful mornings'),
 ('Frostbitten','frostbitten','Frostbitten Minimal Aesthetic Word Winter Cold','winter lovers, snowy walks and frosty mornings'),
 ('Wildflower','wildflower','Wildflower Minimal Aesthetic Word Nature Free Spirit','free spirits, flower lovers and sunny meadows'),
 ('Stargazer','stargazer','Stargazer Minimal Aesthetic Word Night Sky Dreamer','night owls, dreamers and starry skies'),
 ('Quietstrength','quiet strength','Quiet Strength Minimal Aesthetic Word Calm Brave','calm hearts, strong women and gentle courage'),
 ('Goldenhour','golden hour','Golden Hour Minimal Aesthetic Word Sunset Warm','sunset lovers, warm evenings and golden light'),
 ('Homebody','homebody','Homebody Minimal Aesthetic Word Cozy Introvert','cozy introverts, quiet nights and home lovers'),
 ('Slowmornings','slow mornings','Slow Mornings Minimal Aesthetic Coffee Calm Cozy','coffee lovers, calm starts and cozy weekends')]
for k,w,t,kw in ME:
    for r in K.minimal(k,w,t,kw,'en',('light',)): r['grp']='minimal'; rows.append(r)
    for r in K.minimal(k,w,t,kw,'en',('dark',)):
        r['products']=[p for p in r['products'] if p!='Ceramic mug']; r['kinds']=[k2 for k2 in r['kinds'] if k2!='mug']; r['grp']='minimal'; rows.append(r)
# Dubletten
keep,drop=K.dedupe(rows,wdb)
for r in list(keep):
    s=K.norm(' '.join(p[0] for p in r['params']['lines'])) if r['style']=='stack' else K.norm(r['params']['words'][0])
    if s in have: print('TEXTDUP',r['id']); keep.remove(r)
for r in keep:
    assert len(r['desc'])>=75 and len(r['title'])<=60, r['id']
    assert not re.search(r'gift|geschenk|cadeau|regalo',r['title']+r['b1']+r['b2']+r['desc'],re.I), r['id']
    assert not re.search(r'aperol|campari|stanley|grinch|disney|marvel|dry january|veganuary|fifa|\bwm\b|world cup|olymp',json.dumps(r),re.I), r['id']
    if r['shade']=='dark': assert 'Ceramic mug' not in r['products'], r['id']
from collections import Counter
print(len(rows),'keep',len(keep),'drop',[d['id'] for d in drop],Counter(r['grp'] for r in keep))
os.makedirs('/tmp/kt/lean01',exist_ok=True)
for g in ('trend','matrix','valentin','karneval','sarkasmus','minimal'):
    K.save([r for r in keep if r['grp']==g],f'/tmp/kt/lean01/{g}.json')
