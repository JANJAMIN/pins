import sys, json, re
sys.path.insert(0,'/tmp/kt/kit'); import lean_kit as K
wdb=[x for l in open('/tmp/kt/wdb.txt').read().splitlines() for x in l.split(' | ') if x]
src=open('/home/claude/pins/mba/tools/mk_lean.py').read()
exec(src[src.index('def stack'):src.index('EN=K.ALL')])
EN=K.ALL; DE=['.de']
V=[('ValSnackShare',['I SHARE MY','SNACKS','WITH YOU'],'I Share My Snacks With You Funny Valentines Day Love','I share my snacks with you - funny Valentines Day quote for foodie couples and snack lovers.'),
 ('ValBlanketThief',['LOVE YOU','BLANKET','THIEF'],'Love You Blanket Thief Funny Valentines Day Couples','Love you, blanket thief - funny Valentines Day quote for cozy couples, husbands and wives.'),
 ('ValSnoreAnyway',['I LOVE YOU','EVEN WHEN','YOU SNORE'],'Love Even When Snoring Funny Valentines Day Couples','I love you even when you snore - funny Valentines Day quote for married couples and partners.'),
 ('ValLastBite',['I SAVED YOU','THE LAST','BITE'],'I Saved You The Last Bite Funny Foodie Valentines Day','I saved you the last bite - funny Valentines Day quote for foodies, bakers and hungry couples.'),
 ('ValGrumpyInLove',['GRUMPY','BUT','IN LOVE'],'Grumpy But In Love Funny Valentines Day Couple Humor','Grumpy but in love - funny Valentines Day quote for grumpy husbands, wives and morning people.'),
 ('ValRunningPartner',['MY FAVORITE','RUNNING','PARTNER'],'My Favorite Running Partner Funny Runner Valentines','My favorite running partner - funny Valentines Day quote for runner couples and marathon fans.'),
 ('ValBooksCoffeeYou',['BOOKS','COFFEE','AND YOU'],'Books Coffee And You Cute Bookworm Valentines Day','Books, coffee and you - cute Valentines Day quote for bookworms, readers and coffee lovers.'),
 ('ValMarriedTired',['HAPPILY','MARRIED AND','TIRED'],'Happily Married And Tired Funny Valentines Day Humor','Happily married and tired - funny Valentines Day quote for parents, husbands and wives.'),
 ('ValHikingBuddy',['MY FAVORITE','HIKING','BUDDY'],'My Favorite Hiking Buddy Funny Outdoor Valentines','My favorite hiking buddy - funny Valentines Day quote for hiker couples and outdoor lovers.'),
 ('ValNextToYou',['MY FAVORITE','PLACE IS','NEXT TO YOU'],'Favorite Place Next To You Cute Valentines Day Love','My favorite place is next to you - cute Valentines Day quote for couples and long distance love.'),
 ('ValPlantParents',['PLANT','PARENTS','IN LOVE'],'Plant Parents In Love Cute Houseplant Valentines Day','Plant parents in love - cute Valentines Day quote for houseplant couples and gardeners.'),
 ('ValMyDogAndYou',['I LOVE MY DOG','AND','YOU'],'I Love My Dog And You Funny Valentines Day Pet Mom','I love my dog and you - funny Valentines Day quote for dog moms, dog dads and couples.')]
S=[('LowBattery',['LOW BATTERY','DO NOT','DISTURB'],'Low Battery Do Not Disturb Funny Sarcastic Introvert','Low battery, do not disturb - funny sarcastic quote for introverts, tired parents and coworkers.'),
 ('CaringLater',['THINKING','ABOUT CARING','LATER'],'Thinking About Caring Later Funny Sarcastic Humor','Thinking about caring later - funny sarcastic quote for procrastinators and laid back people.'),
 ('SnacksSarcasm',['POWERED BY','SNACKS AND','SARCASM'],'Powered By Snacks And Sarcasm Funny Sarcastic Saying','Powered by snacks and sarcasm - funny quote for snack lovers, students and witty coworkers.'),
 ('OOOMentally',['MENTALLY','OUT OF','OFFICE'],'Mentally Out Of Office Funny Sarcastic Work Humor','Mentally out of office - funny sarcastic quote for office workers, teachers and vacation lovers.'),
 ('HaveOpinions',['I HAVE','OPINIONS','ABOUT THAT'],'I Have Opinions About That Funny Sarcastic Saying','I have opinions about that - funny sarcastic quote for critics, debaters and know it alls.'),
 ('SocialBattery',['SOCIAL','BATTERY','AT 1%'],'Social Battery At 1 Percent Funny Introvert Humor','Social battery at 1% - funny sarcastic quote for introverts, homebodies and party survivors.'),
 ('EyeRoller',['PROFESSIONAL','EYE','ROLLER'],'Professional Eye Roller Funny Sarcastic Mom Humor','Professional eye roller - funny sarcastic quote for moms, students and grumpy coworkers.'),
 ('NotMorningAfternoon',['NOT A MORNING','PERSON OR','AFTERNOON'],'Not A Morning Person Or Afternoon Funny Sarcastic','Not a morning person or afternoon - funny sarcastic quote for night owls and nap lovers.')]
S+=[('EarlyMeetings',['ALLERGIC TO','EARLY','MEETINGS'],'Allergic To Early Meetings Funny Sarcastic Office','Allergic to early meetings - funny sarcastic quote for night owls, office workers and coworkers.'),
 ('SmallTiredCircle',['MY CIRCLE','IS SMALL','AND TIRED'],'My Circle Is Small And Tired Funny Sarcastic Humor','My circle is small and tired - funny sarcastic quote for introverts, moms and best friends.')]
rows_en=[stack(i,l,EN,'en',t,b) for i,l,t,b in V+S]
DEV=[('ValPommesTeilen',['ICH TEILE','MEINE POMMES','MIT DIR'],'Ich Teile Meine Pommes Mit Dir Lustig Valentinstag','Ich teile meine Pommes mit dir - lustiger Spruch zum Valentinstag für Paare und Pommes-Fans.'),
 ('ValZweiGegenAlltag',['WIR ZWEI','GEGEN','DEN ALLTAG'],'Wir Zwei Gegen Den Alltag Valentinstag Paare Spruch','Wir zwei gegen den Alltag - schöner Spruch zum Valentinstag für Ehepaare und Verliebte.'),
 ('ValLieblingssnack',['DU BIST','MEIN','LIEBLINGSSNACK'],'Du Bist Mein Lieblingssnack Lustig Valentinstag','Du bist mein Lieblingssnack - lustiger Spruch zum Valentinstag für Genießer und Paare.'),
 ('ValVerschlafen',['VERLIEBT','VERLOBT','VERSCHLAFEN'],'Verliebt Verlobt Verschlafen Lustig Valentinstag','Verliebt, verlobt, verschlafen - lustiger Spruch zum Valentinstag für Langschläfer und Paare.'),
 ('KeineZeitKaffee',['KEINE ZEIT','ICH MUSS','KAFFEE TRINKEN'],'Keine Zeit Ich Muss Kaffee Trinken Lustiger Spruch','Keine Zeit, ich muss Kaffee trinken - lustiger Spruch für Kaffee-Fans, Kollegen und Morgenmuffel.'),
 ('SchonAufgeregt',['ICH HAB','MICH SCHON','AUFGEREGT'],'Ich Hab Mich Schon Aufgeregt Lustiger Spruch Humor','Ich hab mich schon aufgeregt - lustiger Spruch für Hitzköpfe, Kollegen und Morgenmuffel.'),
 ('ZuMuedeDrama',['ZU MÜDE','FÜR','DRAMA'],'Zu Müde Für Drama Lustiger Sarkastischer Spruch','Zu müde für Drama - lustiger sarkastischer Spruch für Mamas, Papas, Kollegen und Sofa-Fans.'),
 ('SofaRuft',['MEIN SOFA','RUFT','NACH MIR'],'Mein Sofa Ruft Nach Mir Lustiger Spruch Feierabend','Mein Sofa ruft nach mir - lustiger Spruch für Feierabend, Wochenende und alle Couch-Potatoes.')]
DEV+=[('ValDuIchCouch',['DU UND ICH','UND','DIE COUCH'],'Du Ich Und Die Couch Lustig Valentinstag Paare Sofa','Du und ich und die Couch - lustiger Spruch zum Valentinstag für gemütliche Paare und Sofa-Fans.'),
 ('ValKuschelkissen',['DU BIST','MEIN','KUSCHELKISSEN'],'Du Bist Mein Kuschelkissen Lustig Valentinstag Paar','Du bist mein Kuschelkissen - lustiger Spruch zum Valentinstag für Verliebte und Kuschelfans.')]
rows_l=[stack(i,l,DE,'de',t,b) for i,l,t,b in DEV]
rows_l+=[stack('ValTartineFR',['TU ES','LE BEURRE','DE MA TARTINE'],['.fr'],'fr','Tu Es Le Beurre De Ma Tartine Humour Saint Valentin','Tu es le beurre de ma tartine - phrase drôle pour la Saint-Valentin, pour couples gourmands.'),
 stack('ValTiramisuIT',['SEI IL','MIO','TIRAMISÙ'],['.it'],'it','Sei Il Mio Tiramisù Divertente San Valentino Coppia','Sei il mio tiramisù - frase divertente per San Valentino, per coppie golose e amanti dei dolci.'),
 stack('ValTortillaES',['ERES LA','TORTILLA','DE MI VIDA'],['.es'],'es','Eres La Tortilla De Mi Vida Divertido San Valentín','Eres la tortilla de mi vida - frase divertida para San Valentín, para parejas que aman comer.')]
cant=[]
for x in K.CANT_LIST['de']+['Schwimmkurs','Klettern','Tennis','Badminton','Nähkurs','Malkurs','Schach','Boxen','Rudern','Segeln','Tischtennis','Bogenschießen']: cant+=K.cant(x,'de')
ck,_=K.dedupe(cant,wdb); rows_l+=ck[:10]
bd=[]
for y in range(1984,2000):
    for lg in ('de','fr','it','es'): bd+=K.birthday(y,lg,'light')
bk,_=K.dedupe(bd,wdb); rows_l+=bk[:40]
for n,rs in (('LA',rows_en),('LB',rows_l)):
    keep,drop=K.dedupe(rs,wdb); ids=[r['id'] for r in keep]; assert len(ids)==len(set(ids))
    assert all(len(r['desc'])>=75 for r in keep)
    print(n,len(rs),'keep',len(keep),'drop',[d['id'] for d in drop]); K.save(keep,f'/tmp/kt/lean/{n}.json')
print(len(bk[:40]),[r['id'] for r in ck[:10]]); print(sorted({r['id'].split()[2] for r in bk[:40]}))
