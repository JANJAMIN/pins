import sys, json
sys.path.insert(0,'/tmp/kt/kit'); import lean_kit as K
wdb=[x for l in open('/tmp/kt/wdb.txt').read().splitlines() for x in l.split(' | ') if x]
src=open('/home/claude/pins/mba/tools/mk_lean.py').read()
exec(src[src.index('def stack'):src.index('EN=K.ALL')])
EN=K.ALL; DE=['.de']
V=[('ValDishes',['I WOULD DO','THE DISHES','FOR YOU'],'I Would Do The Dishes For You Funny Valentines Day','I would do the dishes for you - funny Valentines Day quote for married couples and true romantics.'),
 ('ValChapter',['YOU ARE','MY FAVORITE','CHAPTER'],'You Are My Favorite Chapter Cute Valentines Book Lover','You are my favorite chapter - cute Valentines Day quote for bookworm couples and reading lovers.'),
 ('ValHikingBuddy',['MY FAVORITE','HIKING','BUDDY'],'My Favorite Hiking Buddy Cute Valentines Day Outdoor','My favorite hiking buddy - cute Valentines Day quote for hiker couples and trail lovers.'),
 ('ValGymPartner',['MY FAVORITE','GYM','PARTNER'],'My Favorite Gym Partner Funny Valentines Day Fitness','My favorite gym partner - funny Valentines Day quote for fitness couples and workout buddies.'),
 ('ValRoadTrip',['MY FAVORITE','ROAD TRIP','CO-PILOT'],'My Favorite Road Trip Co-Pilot Cute Valentines Day','My favorite road trip co-pilot - cute Valentines Day quote for travel couples and adventurers.'),
 ('ValBakingPartner',['MY FAVORITE','BAKING','PARTNER'],'My Favorite Baking Partner Cute Valentines Day Baker','My favorite baking partner - cute Valentines Day quote for baker couples and kitchen lovers.'),
 ('ValSoup',['YOU WARM','MY HEART','LIKE SOUP'],'You Warm My Heart Like Soup Funny Valentines Day Food','You warm my heart like soup - funny Valentines Day quote for foodie couples and cozy homebodies.'),
 ('ValPlants',['I WOULD WATER','YOUR PLANTS','FOREVER'],'I Would Water Your Plants Forever Cute Valentines Day','I would water your plants forever - cute Valentines Day quote for plant lovers and gardener couples.'),
 ('ValSnoring',['I EVEN LOVE','YOUR','SNORING'],'I Even Love Your Snoring Funny Valentines Day Couple','I even love your snoring - funny Valentines Day quote for married couples, husbands and wives.'),
 ('ValCoffeeOrder',['I KNOW YOUR','COFFEE ORDER','BY HEART'],'I Know Your Coffee Order By Heart Cute Valentines Day','I know your coffee order by heart - cute Valentines Day quote for coffee lovers and couples.'),
 ('ValThermostat',['YOU CAN','CONTROL THE','THERMOSTAT'],'You Can Control The Thermostat Funny Valentines Day','You can control the thermostat - funny Valentines Day quote for married couples and homebodies.'),
 ('ValBestTeam',['BEST TEAM','SINCE','DAY ONE'],'Best Team Since Day One Cute Valentines Couple Love','Best team since day one - cute Valentines Day quote for couples, partners and anniversaries.')]
S=[('SnackTester',['PROFESSIONAL','SNACK','TESTER'],'Professional Snack Tester Funny Sarcastic Foodie Humor','Professional snack tester - funny sarcastic quote for foodies, hungry kids and snack lovers.'),
 ('AllergicMornings',['SEVERELY','ALLERGIC TO','MORNINGS'],'Severely Allergic To Mornings Funny Sarcastic Night Owl','Severely allergic to mornings - funny sarcastic quote for night owls, teens and coffee lovers.'),
 ('ChiefBlanket',['CHIEF','BLANKET','OFFICER'],'Chief Blanket Officer Funny Sarcastic Cozy Homebody','Chief blanket officer - funny sarcastic quote for homebodies, nap lovers and cozy winter fans.'),
 ('ListMaker',['PROFESSIONAL','LIST','MAKER'],'Professional List Maker Funny Sarcastic Planner Humor','Professional list maker - funny sarcastic quote for planners, organizers, moms and teachers.'),
 ('PlantCoworkers',['MY PLANTS','ARE MY','COWORKERS'],'My Plants Are My Coworkers Funny Work From Home Humor','My plants are my coworkers - funny sarcastic quote for remote workers and plant lovers.'),
 ('RetiredSmallTalk',['RETIRED','FROM','SMALL TALK'],'Retired From Small Talk Funny Sarcastic Introvert Humor','Retired from small talk - funny sarcastic quote for introverts, homebodies and quiet friends.'),
 ('ShelfSpace',['I NEED','MORE','SHELF SPACE'],'I Need More Shelf Space Funny Bookworm Reader Humor','I need more shelf space - funny sarcastic quote for bookworms, collectors and readers.'),
 ('SleepyIconic',['SLEEPY','BUT','ICONIC'],'Sleepy But Iconic Funny Sarcastic Saying Nap Humor','Sleepy but iconic - funny sarcastic quote for nap lovers, tired moms and confident night owls.')]
DEV=[('ValKaffeeKochen',['ICH KOCH DIR','AUCH','DEN KAFFEE'],'Ich Koch Dir Auch Den Kaffee Lustig Valentinstag Paar','Ich koch dir auch den Kaffee - lustiger Spruch zum Valentinstag für Kaffee-Liebhaber und Paare.'),
 ('ValFernbedienung',['DU DARFST','DIE FERNBEDIENUNG','HABEN'],'Du Darfst Die Fernbedienung Haben Lustig Valentinstag','Du darfst die Fernbedienung haben - lustiger Spruch zum Valentinstag für Ehepaare und Couch-Fans.'),
 ('ValSchnarchen',['ICH LIEB SOGAR','DEIN','SCHNARCHEN'],'Ich Lieb Sogar Dein Schnarchen Lustig Valentinstag Paar','Ich lieb sogar dein Schnarchen - lustiger Spruch zum Valentinstag für Ehepaare, Mann und Frau.'),
 ('ValBrotzeit',['MIT DIR','SCHMECKT JEDE','BROTZEIT'],'Mit Dir Schmeckt Jede Brotzeit Lustig Valentinstag','Mit dir schmeckt jede Brotzeit - lustiger Spruch zum Valentinstag für Genießer und Paare.'),
 ('NichtStur',['ICH BIN','NICHT STUR','NUR ÜBERZEUGT'],'Ich Bin Nicht Stur Nur Überzeugt Lustiger Spruch Humor','Ich bin nicht stur, nur überzeugt - lustiger Spruch für Dickköpfe, Chefs und Rechthaber mit Humor.'),
 ('HalbeKraft',['HEUTE','NUR','HALBE KRAFT'],'Heute Nur Halbe Kraft Lustiger Spruch Büro Montag Humor','Heute nur halbe Kraft - lustiger Spruch für müde Kollegen, Montagsmuffel und Feierabend-Fans.'),
 ('SchonHungrig',['ICH BIN','SCHON WIEDER','HUNGRIG'],'Ich Bin Schon Wieder Hungrig Lustiger Spruch Genießer','Ich bin schon wieder hungrig - lustiger Spruch für Genießer, Naschkatzen und hungrige Teenager.'),
 ('DenkMirMeins',['ICH SAG NIX','ICH DENK','MIR MEINS'],'Sag Nix Denk Mir Meins Lustiger Spruch Humor Kollegen','Ich sag nix, ich denk mir meins - lustiger Spruch für stille Beobachter, Kollegen und Familienfeiern.')]
rows=[stack(i,l,EN,'en',t,b) for i,l,t,b in V+S]+[stack(i,l,DE,'de',t,b) for i,l,t,b in DEV]
for w,t,k in K.COAST:
    for sh in ('light','dark'): rows+=K.coast(w,t,k,sh) if isinstance(K.coast(w,t,k,sh),list) else [K.coast(w,t,k,sh)]
for w,t,k in K.MINDFUL:
    for sh in ('light','dark'): r=K.mindful(w,t,k,sh); rows+=r if isinstance(r,list) else [r]
keep,drop=K.dedupe(rows,wdb); ids=[r['id'] for r in keep]; assert len(ids)==len(set(ids))
print(len(rows),'keep',len(keep),'drop',[d['id'] for d in drop]); print(ids)
K.save(keep,'/tmp/kt/lean6/L6.json')
