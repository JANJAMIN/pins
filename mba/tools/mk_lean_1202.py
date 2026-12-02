import sys, json, re
sys.path.insert(0,'/tmp/kt/kit'); import lean_kit as K
wdb=[x for l in open('/tmp/kt/wdb.txt').read().splitlines() for x in l.split(' | ') if x]
src=open('/home/claude/pins/mba/tools/mk_lean.py').read()
exec(src[src.index('def stack'):src.index('EN=K.ALL')])
EN=K.ALL; DE=['.de']
V=[('ValNotification',['YOU ARE MY','FAVORITE','NOTIFICATION'],'You Are My Favorite Notification Funny Valentines','You are my favorite notification - funny Valentines Day quote for phone addicts, texting couples and long distance love.'),
 ('ValEvenMondays',['I LIKE YOU','EVEN ON','MONDAYS'],'I Like You Even On Mondays Funny Valentines Couples','I like you even on Mondays - funny Valentines Day quote for couples, coworkers and grumpy morning people.'),
 ('ValCoffeeMondays',['WE GO TOGETHER','LIKE COFFEE','AND MONDAYS'],'We Go Together Like Coffee And Mondays Funny Love','We go together like coffee and Mondays - funny Valentines Day quote for coffee lovers and couples.'),
 ('ValMoreThanWeekends',['LOVE YOU','MORE THAN','WEEKENDS'],'Love You More Than Weekends Funny Valentines Day','Love you more than weekends - funny Valentines Day quote for hardworking couples and weekend lovers.'),
 ('ValGameNight',['BE MY','GAME NIGHT','PARTNER'],'Be My Game Night Partner Funny Tabletop Valentines Day','Be my game night partner - funny Valentines Day quote for board game couples and card game fans.'),
 ('ValHeartThief',['CERTIFIED','HEART','THIEF'],'Certified Heart Thief Funny Valentines Day Boys Kids','Certified heart thief - funny Valentines Day quote for boys, kids, teens and charming boyfriends.'),
 ('ValAirFryer',['LOVE IS','IN THE','AIR FRYER'],'Love Is In The Air Fryer Funny Valentines Day Food','Love is in the air fryer - funny Valentines Day food pun for home cooks, foodies and kitchen couples.'),
 ('ValHeartCardio',['YOU MAKE MY','HEART DO','CARDIO'],'You Make My Heart Do Cardio Funny Gym Valentines','You make my heart do cardio - funny Valentines Day gym quote for workout couples and fitness fans.'),
 ('ValDogApproved',['SOULMATE','APPROVED BY','MY DOG'],'Soulmate Approved By My Dog Funny Valentines Couple','Soulmate approved by my dog - funny Valentines Day quote for dog moms, dog dads and couples.'),
 ('ValHomemade',['OUR LOVE','IS','HOMEMADE'],'Our Love Is Homemade Cute Baking Valentines Day','Our love is homemade - cute Valentines Day quote for bakers, home cooks and cozy couples.'),
 ('ValSingleSnacking',['SINGLE','AND','SNACKING'],'Single And Snacking Funny Anti Valentines Day Humor','Single and snacking - funny anti Valentines Day quote for happy singles and snack lovers.'),
 ('ValSpotter',['MY','FAVORITE','SPOTTER'],'My Favorite Spotter Funny Gym Couple Valentines Day','My favorite spotter - funny Valentines Day quote for gym couples, lifters and workout partners.')]
S=[('RespectfullyNo',['RESPECTFULLY','THE ANSWER','IS NO'],'Respectfully The Answer Is No Funny Sarcastic Saying','Respectfully, the answer is no - funny sarcastic quote for introverts, coworkers and busy parents.'),
 ('AvoidingEveryone',['CURRENTLY','AVOIDING','EVERYONE'],'Currently Avoiding Everyone Funny Sarcastic Introvert','Currently avoiding everyone - funny sarcastic quote for introverts, homebodies and tired people.'),
 ('EnergySaving',['I AM IN','ENERGY SAVING','MODE'],'I Am In Energy Saving Mode Funny Sarcastic Lazy Day','I am in energy saving mode - funny sarcastic quote for lazy days, nappers and tired coworkers.'),
 ('PlansNothing',['MY PLANS','FOR TODAY:','NOTHING'],'My Plans For Today Nothing Funny Sarcastic Weekend','My plans for today: nothing - funny sarcastic quote for weekends, vacations and couch lovers.'),
 ('NapRaise',['I NEED','A NAP AND','A RAISE'],'I Need A Nap And A Raise Funny Sarcastic Office Humor','I need a nap and a raise - funny sarcastic quote for office workers, nurses, teachers and coworkers.'),
 ('BlanketAttached',['EMOTIONALLY','ATTACHED TO','MY BLANKET'],'Emotionally Attached To My Blanket Funny Cozy Humor','Emotionally attached to my blanket - funny cozy quote for homebodies, nappers and winter lovers.'),
 ('EmailsInHead',['REPLYING','TO EMAILS','IN MY HEAD'],'Replying To Emails In My Head Funny Office Sarcastic','Replying to emails in my head - funny sarcastic quote for procrastinators and office workers.'),
 ('Overthinker',['CERTIFIED','OVER','THINKER'],'Certified Overthinker Funny Sarcastic Anxious Humor','Certified overthinker - funny sarcastic quote for worriers, planners and people who think too much.')]
rows_en=[stack(i,l,EN,'en',t,b) for i,l,t,b in V+S]
DEV=[('ValKuschelBeauftragter',['OFFIZIELLER','KUSCHEL-','BEAUFTRAGTER'],'Offizieller Kuschelbeauftragter Lustig Valentinstag','Offizieller Kuschelbeauftragter - lustiger Spruch zum Valentinstag für Freund, Ehemann und Kuschelfans.'),
 ('ValBratkartoffeln',['MEIN HERZ','SCHLÄGT FÜR','BRATKARTOFFELN'],'Mein Herz Schlägt Für Bratkartoffeln Lustig Valentinstag','Mein Herz schlägt für Bratkartoffeln - lustiger Spruch zum Valentinstag für Genießer und Paare.'),
 ('ValSofamensch',['MEIN','LIEBLINGS-','SOFAMENSCH'],'Mein Lieblings Sofamensch Lustig Valentinstag Paare','Mein Lieblings-Sofamensch - lustiger Spruch zum Valentinstag für gemütliche Paare und Couch-Fans.'),
 ('ValNudeln',['ICH LIEBE DICH','MEHR ALS','NUDELN'],'Ich Liebe Dich Mehr Als Nudeln Lustig Valentinstag','Ich liebe dich mehr als Nudeln - lustiger Spruch zum Valentinstag für Pasta-Fans und Paare.'),
 ('NichtFaulSparmodus',['NICHT FAUL','NUR IM','ENERGIESPARMODUS'],'Nicht Faul Nur Im Energiesparmodus Lustiger Spruch','Nicht faul, nur im Energiesparmodus - lustiger Spruch für Morgenmuffel, Sofa-Fans und Kollegen.'),
 ('MussNurKaffee',['ICH MUSS','GAR NICHTS','AUSSER KAFFEE'],'Ich Muss Gar Nichts Außer Kaffee Lustiger Spruch','Ich muss gar nichts außer Kaffee - lustiger Spruch für Kaffee-Fans, Morgenmuffel und Kollegen.'),
 ('HeuteNurAnwesend',['HEUTE','NUR','ANWESEND'],'Heute Nur Anwesend Lustiger Sarkastischer Spruch Büro','Heute nur anwesend - lustiger Spruch für müde Kollegen, Schüler und alle im Energiesparmodus.'),
 ('PlanErstmalNix',['PLAN FÜR HEUTE:','ERSTMAL','NIX'],'Plan Für Heute Erstmal Nix Lustiger Spruch Wochenende','Plan für heute: erstmal nix - lustiger Spruch für Wochenende, Urlaub, Rentner und Sofa-Fans.')]
rows_l=[stack(i,l,DE,'de',t,b) for i,l,t,b in DEV]
rows_l+=[stack('ValCamembertFR',['MON CŒUR','FOND COMME','UN CAMEMBERT'],['.fr'],'fr','Mon Cœur Fond Comme Un Camembert Humour Saint Valentin','Mon cœur fond comme un camembert - phrase drôle pour la Saint-Valentin, pour couples gourmands.'),
 stack('ValCremaIT',['SEI LA','CREMA DEL','MIO CAFFÈ'],['.it'],'it','Sei La Crema Del Mio Caffè Divertente San Valentino','Sei la crema del mio caffè - frase divertente per San Valentino, per coppie amanti del caffè.'),
 stack('ValAlioliES',['ERES EL','AJO DE','MI ALIOLI'],['.es'],'es','Eres El Ajo De Mi Alioli Divertido San Valentín Pareja','Eres el ajo de mi alioli - frase divertida para San Valentín, para parejas que aman comer.')]
for x in ['Kochkurs','Häkeln','Stricken','Theaterprobe','Bowling','Imkern','Gartenarbeit','Tauchkurs','Golf','Basketball']: rows_l+=K.cant(x,'de')
for y in (1960,1963,1965,1968,1970,1973,1975,1978,1980,1983):
    for lg in ('de','fr','it','es'): rows_l+=K.birthday(y,lg,'light')
for n,rs in (('LA',rows_en),('LB',rows_l)):
    keep,drop=K.dedupe(rs,wdb); ids=[r['id'] for r in keep]; assert len(ids)==len(set(ids))
    print(n,len(rs),'keep',len(keep),'drop',[d['id'] for d in drop]); K.save(keep,f'/tmp/kt/lean/{n}.json')
