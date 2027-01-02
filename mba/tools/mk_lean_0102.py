# 02.01.2027: Lean MBAQ stack - (A) trend_2027-01-02 (TOP-3 Lock In/Biathlon-Ski/Stricken ES-IT-FR H+D, Rest 1 Variante), (C) kombinatorik_matrix (Luecken),
# (D) valentin_2027, (E) Karneval saisonplan (bis 15.01.), (F) Sarkasmus EN/DE, (G) Minimal EN. Basis mk_lean_0101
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

# (A) TREND trend_2027-01-02 - TOP-3 H+D
TR=[('enus','TrendLockedIn2027',['LOCKED IN','FOR','2027'],'Locked In For 2027 Funny New Year Focus Motivation','Locked in for 2027'),
 ('enus','TrendCurrentlyLockedIn',['CURRENTLY','LOCKED','IN'],'Currently Locked In Funny Focus Mode Slang Humor','Currently locked in'),
 ('enus','TrendLockInSeason',['LOCK IN SEASON','HAS','STARTED'],'Lock In Season Has Started Funny Motivation Goals','Lock in season has started'),
 ('de','TrendSofaBiathlet',['BIATHLON?','ICH BIN','DABEI'],'Biathlon Ich Bin Dabei Lustig Wintersport Fan Sofa','Biathlon? Ich bin dabei'),
 ('de','TrendFebruarBiathlon',['MEIN FEBRUAR','GEHÖRT DEM','BIATHLON'],'Mein Februar Gehört Dem Biathlon Lustig Wintersport','Mein Februar gehört dem Biathlon'),
 ('fr','TrendAccroBiathlon',['ACCRO','AU','BIATHLON'],'Accro Au Biathlon Drôle Sport Hiver Ski Fan','Accro au biathlon'),
 ('it','TrendVivoBiathlon',['VIVO','PER IL','BIATHLON'],'Vivo Per Il Biathlon Divertente Sport Invernali Fan','Vivo per il biathlon'),
 ('enus','TrendSkiSeasonFavorite',['SKI SEASON','IS MY FAVORITE','SEASON'],'Ski Season Is My Favorite Funny Skiing Winter Sports','Ski season is my favorite season'),
 ('es','TrendTejerSuperpoder',['MI SUPERPODER','ES','TEJER'],'Mi Superpoder Es Tejer Divertido Punto Lana Ganchillo','Mi superpoder es tejer'),
 ('es','TrendUnaVueltaMas',['UNA VUELTA MÁS','Y ME','ACUESTO'],'Una Vuelta Más Y Me Acuesto Divertido Tejer Lana','Una vuelta más y me acuesto'),
 ('it','TrendAncoraUnGiro',['ANCORA UN GIRO','E POI','DORMO'],'Ancora Un Giro E Poi Dormo Divertente Maglia Lana','Ancora un giro e poi dormo'),
 ('fr','TrendEncoreUnRang',['ENCORE UN RANG','ET JE','DORS'],'Encore Un Rang Et Je Dors Drôle Tricot Laine','Encore un rang et je dors')]
for lang,i,l,t,s in TR: rows+=mk(lang,i,l,t,s,grp='trend')
TR2=[('enus','TrendLetGrandmaCook',['LET','GRANDMA','COOK'],'Let Grandma Cook Funny Kitchen Slang Family Humor','Let Grandma cook','dark'),
 ('enus','TrendLetDadCook',['LET','DAD','COOK'],'Let Dad Cook Funny Grill Kitchen Slang Father Humor','Let Dad cook','light'),
 ('de','TrendWintermensch',['ICH BIN','WINTER-','MENSCH'],'Ich Bin Wintermensch Lustig Schnee Kälte Spruch','Ich bin Wintermensch','dark'),
 ('enus','TrendColdOutsideCozy',['COLD OUTSIDE','COZY','INSIDE'],'Cold Outside Cozy Inside Funny Winter Homebody Humor','Cold outside, cozy inside','light'),
 ('enus','TrendSnowDayEnjoyer',['PROFESSIONAL','SNOW DAY','ENJOYER'],'Professional Snow Day Enjoyer Funny Winter Humor','Professional snow day enjoyer','dark'),
 ('enus','TrendSoupLoveLanguage',['SOUP IS','MY LOVE','LANGUAGE'],'Soup Is My Love Language Funny Foodie Winter Humor','Soup is my love language','light'),
 ('de','TrendSuppeLiebessprache',['ICH BIN','TEAM','SUPPE'],'Ich Bin Team Suppe Lustig Koch Genießer Winter','Ich bin Team Suppe','dark'),
 ('enus','TrendRadarForFun',['I CHECK','THE RADAR','FOR FUN'],'I Check The Radar For Fun Funny Weather Nerd Humor','I check the radar for fun','dark'),
 ('enus','TrendDarkChocLove',['TEAM','DARK','CHOCOLATE'],'Team Dark Chocolate Funny Foodie Sweet Tooth Humor','Team dark chocolate','dark'),
 ('it','TrendTeamPistacchio',['TEAM','PISTACCHIO','SEMPRE'],'Team Pistacchio Sempre Divertente Dolci Goloso','Team pistacchio sempre','light'),
 ('enus','TrendWriteInCursive',['I STILL','WRITE IN','CURSIVE'],'I Still Write In Cursive Funny Retro Handwriting','I still write in cursive','light'),
 ('enus','TrendStrumForSnacks',['WILL STRUM','FOR','SNACKS'],'Will Strum For Snacks Funny Ukulele Music Humor','Will strum for snacks','light'),
 ('enus','TrendProudMailCarrier',['PROUD','MAIL','CARRIER'],'Proud Mail Carrier Funny Postal Worker Job Humor','Proud mail carrier','dark'),
 ('de','TrendKuschelbeauftragte',['ICH BIN','KUSCHEL-','PROFI'],'Ich Bin Kuschelprofi Lustig Spruch Damen Herren','Ich bin Kuschelprofi','light'),
 ('enus','TrendShakeForTips',['WILL SHAKE','FOR','TIPS'],'Will Shake For Tips Funny Bartender Job Humor','Will shake for tips','dark'),
 ('fr','TrendBarmanTresFier',['BARMAN','ET TRÈS','FIER'],'Barman Et Très Fier Drôle Métier Bar Cocktail','Barman et très fier','dark'),
 ('it','TrendGuidaTuristica',['SEGUITEMI,','SONO LA','GUIDA'],'Seguitemi Sono La Guida Turistica Divertente Viaggi','Seguitemi, sono la guida','light'),
 ('enus','TrendCurlingCardio',['CURLING','IS MY','CARDIO'],'Curling Is My Cardio Funny Winter Sport Humor','Curling is my cardio','dark'),
 ('en','TrendCheckmateCoffee',['CHECKMATE','BEFORE','COFFEE'],'Checkmate Before Coffee Funny Chess Player Humor','Checkmate before coffee','dark'),
 ('de','TrendSchachmattFruehstueck',['FRÜHSTÜCK?','ERST','SCHACHMATT'],'Frühstück Erst Schachmatt Lustig Schach Spieler','Frühstück? Erst Schachmatt','dark'),
 ('enus','TrendSledDogMom',['SLED','DOG','MOM'],'Sled Dog Mom Funny Husky Musher Winter Humor','Sled dog mom','dark'),
 ('enus','TrendWeekendsDirtBikes',['WEEKENDS','ARE FOR','DIRT BIKES'],'Weekends Are For Dirt Bikes Funny Motocross Rider','Weekends are for dirt bikes','dark'),
 ('es','TrendLenguaSignos',['APRENDO','LENGUA DE','SIGNOS'],'Aprendo Lengua De Signos Divertido Idiomas','Aprendo lengua de signos','light'),
 ('enus','TrendBakeForMyDog',['I BAKE','FOR MY','DOG'],'I Bake For My Dog Funny Dog Mom Dad Treats Humor','I bake for my dog','light'),
 ('de','TrendBackeFuerHund',['ICH BACKE','FÜR MEINEN','HUND'],'Ich Backe Für Meinen Hund Lustig Hundemama Spruch','Ich backe für meinen Hund','light')]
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
VB={'de':'Lustiger Anti-Valentinstag-Humor für Hundeliebhaber, Katzenfans und glückliche Singles - für den 14. Februar und jeden Tag.',
    'fr':'Humour anti Saint-Valentin pour les amoureux des chiens et des chats et les célibataires heureux - pour le 14 février et tous les jours.',
    'es':'Humor anti San Valentín para amantes de perros y gatos y solteros felices - para el 14 de febrero y cada día.'}
VD={'de':'{s}. Kräftige lustige Typo mit Balken. Ein witziges Statement zum Valentinstag für Hundemamas, Hundepapas, Katzenfans und glückliche Singles.',
    'fr':'{s}. Typographie drôle et audacieuse avec une barre de couleur. Une phrase pleine d humour pour la Saint-Valentin et les fans d animaux.',
    'es':'{s}. Tipografía divertida y llamativa con barra de color. Una frase con humor para San Valentín y todos los amantes de los animales.'}
AV=[('en','ValValentineMyCouch',['MY VALENTINE','IS MY','COUCH'],'My Valentine Is My Couch Funny Anti Valentines Homebody','My Valentine is my couch'),
 ('enus','ValRosesForTacos',['WILL TRADE','ROSES FOR','TACOS'],'Will Trade Roses For Tacos Funny Anti Valentines Foodie','Will trade roses for tacos'),
 ('enus','ValHerFavoriteHuman',['HER','FAVORITE','HUMAN'],'Her Favorite Human Couple Matching Valentines Love','Her favorite human'),
 ('enus','ValHisFavoriteHuman',['HIS','FAVORITE','HUMAN'],'His Favorite Human Couple Matching Valentines Love','His favorite human')]
for lang,i,l,t,s in AV: rows+=mk(lang,i,l,t,s,brand='Sarcastic Saying Studio',b2=AB if 'Human' not in i else 'Cute matching couple typography for husband and wife, boyfriend and girlfriend - for Valentines Day, anniversaries and date night.',desc=AD if 'Human' not in i else '{s}. Bold typography for couples. A sweet matching statement for Valentines Day, anniversaries, honeymoon photos and date night.',grp='valentin')
VB['it']='Umorismo anti San Valentino per amanti di cani e gatti e single felici - per il 14 febbraio e ogni giorno.'
VD['it']='{s}. Tipografia divertente e audace con barra colorata. Una frase ironica per San Valentino e per tutti gli amanti degli animali.'
for lang,i,l,t,s in [('de','ValSofaMeinValentin',['MEIN SOFA','IST MEIN','VALENTIN'],'Mein Sofa Ist Mein Valentin Lustig Anti Valentinstag','Mein Sofa ist mein Valentin'),
 ('fr','ValChienMonValentin',['MON CHIEN','EST MON','VALENTIN'],'Mon Chien Est Mon Valentin Drôle Saint Valentin','Mon chien est mon valentin'),
 ('it','ValCaneMioValentino',['IL MIO CANE','È IL MIO','VALENTINO'],'Il Mio Cane È Il Mio Valentino Divertente Cani','Il mio cane è il mio Valentino'),
 ('es','ValGatoSanValentin',['SAN VALENTÍN?','TENGO','GATO'],'San Valentín Tengo Gato Divertido Gatos Humor','San Valentín? Tengo gato')]:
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
KA=[('de','KarnHeuteBinIchJeck',['HEUTE','BIN ICH','JECK'],'Heute Bin Ich Jeck Lustig Karneval Fasching Narr','Heute bin ich jeck'),
 ('de','KarnAlaafHelauBeides',['ALAAF ODER HELAU?','ICH KANN','BEIDES'],'Alaaf Oder Helau Ich Kann Beides Lustig Karneval','Alaaf oder Helau? Ich kann beides'),
 ('de','KarnFuenfteJahreszeit',['FÜNFTE','JAHRESZEIT,','ERSTE LIEBE'],'Fünfte Jahreszeit Erste Liebe Lustig Karneval Jeck','Fünfte Jahreszeit, erste Liebe'),
 ('enus','KarnBeadsBeforeBreakfast',['BEADS','BEFORE','BREAKFAST'],'Beads Before Breakfast Funny Mardi Gras Parade','Beads before breakfast'),
 ('de','KarnKostuemAnAlltagAus',['KOSTÜM AN,','ALLTAG','AUS'],'Kostüm An Alltag Aus Lustig Karneval Fasching Jeck','Kostüm an, Alltag aus'),
 ('enus','KarnHereForParade',['JUST HERE','FOR THE','PARADE'],'Just Here For The Parade Funny Mardi Gras Carnival','Just here for the parade'),
 ('it','KarnReginaCarnevale',['IL CARNEVALE','È LA MIA','FESTA'],'Il Carnevale È La Mia Festa Divertente Maschere','Il Carnevale è la mia festa'),
 ('es','KarnModoCarnaval',['MODO','CARNAVAL','ACTIVADO'],'Modo Carnaval Activado Divertido Disfraces Fiesta','Modo carnaval activado')]
for lang,i,l,t,s in KA:
    L=lang if lang!='enus' else 'en'
    rows+=mk(lang,i,l,t,s,b2=KB[L],desc=KD[L],grp='karneval')
# (F) SARKASMUS EN (alle 6, dunkel) + DE (dunkel)
SA=[('en','JanuaryIsLong',['JANUARY HAS','BEEN LONG','THIS YEAR'],'January Has Been Long This Year Funny Sarcastic Humor','January has been long this year'),
 ('en','OutOfOfficeMentally',['OUT OF OFFICE','MENTALLY','SINCE 9AM'],'Out Of Office Mentally Since 9am Funny Work Humor','Out of office mentally since 9am'),
 ('en','PoweredByLeftovers',['RUNNING ON','LEFTOVERS AND','SPITE'],'Running On Leftovers And Spite Funny Sarcastic Humor','Running on leftovers and spite'),
 ('en','SarcasmLoading',['SARCASM','LOADING','PLEASE WAIT'],'Sarcasm Loading Please Wait Funny Sarcastic Humor','Sarcasm loading, please wait'),
 ('en','ProfessionalSnackCritic',['PROFESSIONAL','SNACK','CRITIC'],'Professional Snack Critic Funny Foodie Sarcastic','Professional snack critic'),
 ('en','OnlyHereForSnacks',['I ONLY CAME','FOR THE','SNACKS'],'I Only Came For The Snacks Funny Party Sarcastic','I only came for the snacks'),
 ('en','PeopledEnoughToday',["I'VE PEOPLED",'ENOUGH','TODAY'],'Peopled Enough Today Funny Introvert Sarcastic Humor',"I've peopled enough today"),
 ('en','ProfessionalOverthinker',['PROFESSIONAL','OVER-','THINKER'],'Professional Overthinker Funny Sarcastic Anxiety Humor','Professional overthinker'),
 ('en','NapFromMyNap',['I NEED A NAP','FROM MY','NAP'],'I Need A Nap From My Nap Funny Lazy Sarcastic Humor','I need a nap from my nap'),
 ('en','AdultingExpired',['MY ADULTING','LICENSE HAS','EXPIRED'],'My Adulting License Has Expired Funny Sarcastic Humor','My adulting license has expired'),
 ('de','DeMontagHalbNeun',['MONTAG','UM HALB NEUN?','NÖ.'],'Montag Um Halb Neun Nö Lustiger Spruch Büro Kollegen','Montag um halb neun? Nö.'),
 ('de','DeBinDaAberNicht',['ICH BIN DA,','NUR NICHT','WACH'],'Ich Bin Da Nur Nicht Wach Lustiger Spruch Büro Morgen','Ich bin da, nur nicht wach'),
 ('de','DeSofaRuft',['DAS SOFA RUFT,','ICH','KOMME'],'Das Sofa Ruft Ich Komme Lustiger Spruch Faul Couch','Das Sofa ruft, ich komme')]
for lang,i,l,t,s in SA: rows+=mk(lang,i,l,t,s,('dark',),grp='sarkasmus')
# (G) MINIMAL WORD EN (H+D, dunkel ohne Tasse)
ME=[('Softlanding','soft landing','Soft Landing Minimal Aesthetic Word Calm Gentle','calm souls, gentle hearts and slow weekends'),
 ('Snowglow','snow glow','Snow Glow Minimal Aesthetic Winter Cozy Word','winter lovers, snowy evenings and cozy nights'),
 ('Brightside','bright side','Bright Side Minimal Aesthetic Positive Word','optimists, sunny minds and hopeful hearts'),
 ('Unhurried','unhurried','Unhurried Minimal Aesthetic Word Slow Living','slow living fans, calm souls and easy mornings'),
 ('Calmmind','calm mind','Calm Mind Minimal Aesthetic Word Peaceful Quiet','calm souls, quiet mornings and peaceful hearts'),
 ('Gentlesoul','gentle soul','Gentle Soul Minimal Aesthetic Word Kind Soft','gentle hearts, kind friends and quiet souls'),
 ('Newlight','new light','New Light Minimal Aesthetic Word Fresh Start','new beginnings, bright mornings and hopeful minds'),
 ('Cozyseason','cozy season','Cozy Season Minimal Aesthetic Word Winter Warm','cozy homebodies, warm blankets and slow evenings'),
 ('Tenderhearted','tenderhearted','Tenderhearted Minimal Aesthetic Word Kind Soft','kind souls, caring friends and soft hearts'),
 ('Wintersun','winter sun','Winter Sun Minimal Aesthetic Word Cozy Season','winter walkers, frosty mornings and golden light')]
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
os.makedirs('/tmp/kt/lean02',exist_ok=True)
for g in ('trend','matrix','valentin','karneval','sarkasmus','minimal'):
    K.save([r for r in keep if r['grp']==g],f'/tmp/kt/lean02/{g}.json')
