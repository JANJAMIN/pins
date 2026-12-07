import sys, json
sys.path.insert(0,'/tmp/kt/kit'); import lean_kit as K
wdb=[x for l in open('/tmp/kt/wdb.txt').read().splitlines() for x in l.split(' | ') if x]
src=open('/home/claude/pins/mba/tools/mk_lean.py').read()
exec(src[src.index('def stack'):src.index('EN=K.ALL')])
EN=K.ALL
def vd(s,who='couples and true romantics'): return s
V=[('ValLastSlice',['YOU CAN HAVE','THE LAST','SLICE'],'You Can Have The Last Slice Funny Valentines Day Pizza','You can have the last slice - funny Valentines Day quote for pizza lovers and foodie couples.'),
 ('ValShareFries',['I SHARE','MY FRIES','WITH YOU'],'I Share My Fries With You Cute Valentines Day Foodie','I share my fries with you - cute Valentines Day quote for foodie couples and snack lovers.'),
 ('ValBlanketHog',['YOU ARE','MY FAVORITE','BLANKET HOG'],'You Are My Favorite Blanket Hog Funny Valentines Day','You are my favorite blanket hog - funny Valentines Day quote for married couples and cozy homebodies.'),
 ('ValPausedShow',['I PAUSED','THE SHOW','FOR YOU'],'I Paused The Show For You Funny Valentines Day Couple','I paused the show for you - funny Valentines Day quote for binge watchers and couch potato couples.'),
 ('ValGroceryBuddy',['MY FAVORITE','GROCERY','BUDDY'],'My Favorite Grocery Buddy Cute Valentines Day Couple','My favorite grocery buddy - cute Valentines Day quote for couples who love errands together.'),
 ('ValCampingBuddy',['MY FAVORITE','CAMPING','BUDDY'],'My Favorite Camping Buddy Cute Valentines Day Outdoor','My favorite camping buddy - cute Valentines Day quote for camper couples and outdoor lovers.'),
 ('ValCoParentDog',['CO-PARENTING','THE DOG','WITH YOU'],'Co-Parenting The Dog With You Cute Valentines Day Pet','Co-parenting the dog with you - cute Valentines Day quote for dog mom and dog dad couples.'),
 ('ValCoParentCat',['CO-PARENTING','THE CAT','WITH YOU'],'Co-Parenting The Cat With You Cute Valentines Day Pet','Co-parenting the cat with you - cute Valentines Day quote for cat mom and cat dad couples.'),
 ('ValLeftovers',['YOU CAN EAT','MY','LEFTOVERS'],'You Can Eat My Leftovers Funny Valentines Day Foodie','You can eat my leftovers - funny Valentines Day quote for hungry husbands, wives and foodies.'),
 ('ValSnoozeAlarm',['I SNOOZE','THE ALARM','FOR US'],'I Snooze The Alarm For Us Funny Valentines Day Couple','I snooze the alarm for us - funny Valentines Day quote for sleepy couples and night owls.'),
 ('ValColdFeet',['I PUT UP','WITH YOUR','COLD FEET'],'I Put Up With Your Cold Feet Funny Valentines Day Love','I put up with your cold feet - funny Valentines Day quote for married couples in winter.'),
 ('ValKaraokeDuet',['MY FAVORITE','KARAOKE','DUET'],'My Favorite Karaoke Duet Cute Valentines Day Singing','My favorite karaoke duet - cute Valentines Day quote for singing couples and music lovers.')]
S=[('NapsChaos',['POWERED BY','NAPS AND','CHAOS'],'Powered By Naps And Chaos Funny Sarcastic Mom Humor','Powered by naps and chaos - funny sarcastic quote for busy moms, students and night owls.'),
 ('CouchInspector',['CERTIFIED','COUCH','INSPECTOR'],'Certified Couch Inspector Funny Sarcastic Lazy Day','Certified couch inspector - funny sarcastic quote for homebodies, nap lovers and lazy weekends.'),
 ('LeftoverPatience',['RUNNING ON','LEFTOVER','PATIENCE'],'Running On Leftover Patience Funny Sarcastic Parent','Running on leftover patience - funny sarcastic quote for parents, teachers and nurses.'),
 ('CameSawLeft',['I CAME','I SAW','I LEFT EARLY'],'I Came I Saw I Left Early Funny Sarcastic Introvert','I came, I saw, I left early - funny sarcastic quote for introverts and party poopers.'),
 ('GroupChatManager',['MANAGER OF','THE','GROUP CHAT'],'Manager Of The Group Chat Funny Sarcastic Friends','Manager of the group chat - funny sarcastic quote for best friends, moms and planners.'),
 ('JudgingPlaylist',['QUIETLY','JUDGING','YOUR PLAYLIST'],'Quietly Judging Your Playlist Funny Sarcastic Music Fan','Quietly judging your playlist - funny sarcastic quote for music snobs, DJs and audiophiles.'),
 ('NapAndPlan',['I NEED','A NAP','AND A PLAN'],'I Need A Nap And A Plan Funny Sarcastic Tired Humor','I need a nap and a plan - funny sarcastic quote for tired moms, students and coworkers.'),
 ('DeadlinesSleepy',['DEADLINES','MAKE ME','SLEEPY'],'Deadlines Make Me Sleepy Funny Sarcastic Office Humor','Deadlines make me sleepy - funny sarcastic quote for coworkers, students and procrastinators.')]
DEV=[('ValFuesseWaermen',['ICH WÄRM DIR','AUCH','DIE FÜSSE'],'Ich Wärm Dir Auch Die Füße Lustig Valentinstag Paar','Ich wärm dir auch die Füße - lustiger Spruch zum Valentinstag für Ehepaare und Frostbeulen.'),
 ('ValPlatzNebenDir',['MEIN LIEBSTER','PLATZ','NEBEN DIR'],'Mein Liebster Platz Neben Dir Süß Valentinstag Paar','Mein liebster Platz neben dir - süßer Spruch zum Valentinstag für Paare, Mann und Frau.'),
 ('ValTeilPizza',['ICH TEIL','SOGAR','MEINE PIZZA'],'Ich Teil Sogar Meine Pizza Lustig Valentinstag Paar','Ich teil sogar meine Pizza - lustiger Spruch zum Valentinstag für Genießer und verliebte Paare.'),
 ('NichtFaulSparsam',['ICH BIN','NICHT FAUL','NUR SPARSAM'],'Ich Bin Nicht Faul Nur Sparsam Lustiger Spruch Humor','Ich bin nicht faul, nur sparsam mit Energie - lustiger Spruch für Sofa-Fans und Morgenmuffel.'),
 ('MontagKannWeg',['MONTAG','KANN','WEG'],'Montag Kann Weg Lustiger Spruch Büro Kollegen Humor','Montag kann weg - lustiger Spruch für Montagsmuffel, müde Kollegen und Feierabend-Fans.'),
 ('FeierabendWort',['FEIERABEND','IST MEIN','LIEBLINGSWORT'],'Feierabend Ist Mein Lieblingswort Lustiger Spruch Büro','Feierabend ist mein Lieblingswort - lustiger Spruch für Kollegen, Handwerker und Büro-Helden.'),
 ('KeinPlanSnacks',['KEIN PLAN','ABER','SNACKS'],'Kein Plan Aber Snacks Lustiger Spruch Genießer Humor','Kein Plan, aber Snacks - lustiger Spruch für Genießer, Naschkatzen und spontane Freunde.')]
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
KA=[('de','KarnKostuemImKopf',['MEIN KOSTÜM','IST','IM KOPF'],'Mein Kostüm Ist Im Kopf Lustig Karneval Fasching Jeck'),
 ('de','KarnKostuemWaesche',['MEIN KOSTÜM','IST NOCH IN DER','WÄSCHE'],'Mein Kostüm Ist Noch In Der Wäsche Karneval Fasching'),
 ('de','KarnNurNochHelau',['AB HEUTE','NUR NOCH','HELAU'],'Ab Heute Nur Noch Helau Lustig Karneval Fasching Narr'),
 ('de','KarnAlaafModus',['ALAAF','MODUS','AKTIVIERT'],'Alaaf Modus Aktiviert Lustig Karneval Köln Jeck Narr'),
 ('de','KarnKostuemVerhandelbar',['KOSTÜM','NICHT','VERHANDELBAR'],'Kostüm Nicht Verhandelbar Lustig Karneval Fasching'),
 ('de','KarnVerkleidetAlsIch',['VERKLEIDET','ALS','ICH SELBST'],'Verkleidet Als Ich Selbst Lustig Karneval Fasching Faul'),
 ('de','KarnNurWegenKamelle',['NUR WEGEN','DER','KAMELLE'],'Nur Wegen Der Kamelle Lustig Karneval Rosenmontag Zug'),
 ('de','KarnOffiziellJeck',['HEUTE','OFFIZIELL','JECK'],'Heute Offiziell Jeck Lustig Karneval Fasching Narren'),
 ('de','KarnSchunkelnSport',['SCHUNKELN','IST AUCH','SPORT'],'Schunkeln Ist Auch Sport Lustig Karneval Fasching Jeck'),
 ('de','KarnRosenmontagFeiertag',['ROSENMONTAG','IST MEIN','FEIERTAG'],'Rosenmontag Ist Mein Feiertag Lustig Karneval Jeck'),
 ('en','CarnCostumeLoading',['COSTUME','LOADING','PLEASE WAIT'],'Costume Loading Please Wait Funny Carnival Lazy Party'),
 ('en','CarnCostumeLaundry',['MY COSTUME','IS IN THE','LAUNDRY'],'My Costume Is In The Laundry Funny Carnival Lazy Party'),
 ('en','CarnConfettiCardio',['CONFETTI','IS MY','CARDIO'],'Confetti Is My Cardio Funny Carnival Mardi Gras Party'),
 ('fr','CarnaDeguisementMachine',['MON DÉGUISEMENT','EST DANS','LA MACHINE'],'Mon Déguisement Est Dans La Machine Drôle Carnaval'),
 ('fr','CarnaModeActive',['MODE','CARNAVAL','ACTIVÉ'],'Mode Carnaval Activé Humour Drôle Fête Déguisée'),
 ('it','CarneCostumeLavatrice',['IL MIO COSTUME','È ANCORA IN','LAVATRICE'],'Il Mio Costume È Ancora In Lavatrice Carnevale Ironia'),
 ('it','CarneModalitaAttiva',['MODALITÀ','CARNEVALE','ATTIVA'],'Modalità Carnevale Attiva Divertente Festa Maschera'),
 ('es','CarnaDisfrazLavadora',['MI DISFRAZ','ESTÁ EN LA','LAVADORA'],'Mi Disfraz Está En La Lavadora Divertido Carnaval'),
 ('es','CarnaModoActivado',['MODO','CARNAVAL','ACTIVADO'],'Modo Carnaval Activado Divertido Fiesta Disfraces')]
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
import os; os.makedirs('/tmp/kt/lean7',exist_ok=True); K.save(keep,'/tmp/kt/lean7/L7.json')
