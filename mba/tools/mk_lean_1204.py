import sys, json, re
sys.path.insert(0,'/tmp/kt/kit'); import lean_kit as K
wdb=[x for l in open('/tmp/kt/wdb.txt').read().splitlines() for x in l.split(' | ') if x]
src=open('/home/claude/pins/mba/tools/mk_lean.py').read()
exec(src[src.index('def stack'):src.index('EN=K.ALL')])
EN=K.ALL; DE=['.de']
V=[('ValWorthBed',['YOU ARE WORTH','GETTING OUT','OF BED FOR'],'You Are Worth Getting Out Of Bed For Funny Valentines','You are worth getting out of bed for - funny Valentines Day quote for sleepy couples and night owls.'),
 ('ValNotification',['YOU ARE MY','FAVORITE','NOTIFICATION'],'You Are My Favorite Notification Cute Valentines Day','You are my favorite notification - cute Valentines Day quote for texting couples and long distance love.'),
 ('ValHoldRemote',['I LET YOU','HOLD THE','REMOTE'],'I Let You Hold The Remote Funny Valentines Day Couple','I let you hold the remote - funny Valentines Day quote for married couples, husbands and wives.'),
 ('ValFoldLaundry',['LOVE IS','FOLDING YOUR','LAUNDRY'],'Love Is Folding Your Laundry Funny Valentines Day Humor','Love is folding your laundry - funny Valentines Day quote for busy parents, spouses and roommates.'),
 ('ValCoffeeKisses',['COFFEE FIRST','THEN','KISSES'],'Coffee First Then Kisses Funny Valentines Day Couple','Coffee first, then kisses - funny Valentines Day quote for coffee lovers and morning grumps.'),
 ('ValCatApproves',['MY CAT','APPROVES','OF YOU'],'My Cat Approves Of You Funny Valentines Day Kitty Love','My cat approves of you - funny Valentines Day quote for cat moms, cat dads and couples.'),
 ('ValDogLikesYou',['MY DOG LIKES YOU','SO I','DO TOO'],'My Dog Likes You So I Do Too Funny Valentines Day','My dog likes you so I do too - funny Valentines Day quote for dog moms, dog dads and couples.'),
 ('ValRoommate',['MARRIED TO','MY FAVORITE','ROOMMATE'],'Married To My Favorite Roommate Funny Valentines Day','Married to my favorite roommate - funny Valentines Day quote for husbands, wives and newlyweds.'),
 ('ValSpotter',['SPOTTER','FOR','LIFE'],'Spotter For Life Funny Gym Couple Valentines Day Humor','Spotter for life - funny Valentines Day quote for gym couples, lifters and workout partners.'),
 ('ValCozyNights',['COZY NIGHTS','WITH','MY PERSON'],'Cozy Nights With My Person Cute Valentines Day Couple','Cozy nights with my person - cute Valentines Day quote for homebodies and cozy couples.'),
 ('ValGroceryBuddy',['MY FAVORITE','GROCERY','BUDDY'],'My Favorite Grocery Buddy Funny Valentines Day Couple','My favorite grocery buddy - funny Valentines Day quote for foodie couples and married partners.'),
 ('ValTriviaPartner',['TRIVIA NIGHT','PARTNER','FOR LIFE'],'Trivia Night Partner For Life Funny Valentines Quiz','Trivia night partner for life - funny Valentines Day quote for quiz teams, nerds and couples.'),
 ('ValBoardGame',['MY FAVORITE','BOARD GAME','OPPONENT'],'My Favorite Board Game Opponent Funny Valentines Day','My favorite board game opponent - funny Valentines Day quote for game night couples and nerds.'),
 ('ValCoPilot',['MY FAVORITE','ROAD TRIP','CO-PILOT'],'My Favorite Road Trip Co-Pilot Cute Valentines Day','My favorite road trip co-pilot - cute Valentines Day quote for travel couples and adventurers.')]
S=[('PatienceBackorder',['MY PATIENCE','IS ON','BACKORDER'],'My Patience Is On Backorder Funny Sarcastic Saying','My patience is on backorder - funny sarcastic quote for moms, teachers and tired coworkers.'),
 ('IgnoringInbox',['CURRENTLY','IGNORING','MY INBOX'],'Currently Ignoring My Inbox Funny Sarcastic Office','Currently ignoring my inbox - funny sarcastic quote for office workers and email haters.'),
 ('ZeroPlans',['ZERO PLANS','ALL','WEEKEND'],'Zero Plans All Weekend Funny Sarcastic Introvert Humor','Zero plans all weekend - funny sarcastic quote for introverts, homebodies and nap lovers.'),
 ('OverthinkerBirth',['EXPERT','OVERTHINKER','SINCE BIRTH'],'Expert Overthinker Since Birth Funny Sarcastic Saying','Expert overthinker since birth - funny sarcastic quote for anxious minds and deep thinkers.'),
 ('ReadTerms',['I READ','THE TERMS AND','CONDITIONS'],'I Read The Terms And Conditions Funny Sarcastic Nerd','I read the terms and conditions - funny sarcastic quote for nerds, lawyers and rule followers.'),
 ('EnergySaving',['NOT LAZY','JUST IN','POWER SAVE MODE'],'Not Lazy Just In Power Save Mode Funny Sarcastic Nap','Not lazy, just in power save mode - funny sarcastic quote for nap lovers and tired gamers.'),
 ('SnackSupervisor',['PROFESSIONAL','SNACK','SUPERVISOR'],'Professional Snack Supervisor Funny Sarcastic Foodie','Professional snack supervisor - funny sarcastic quote for foodies, moms and hungry coworkers.'),
 ('NapSchedule',['ASK ME','ABOUT MY','NAP SCHEDULE'],'Ask Me About My Nap Schedule Funny Sarcastic Humor','Ask me about my nap schedule - funny sarcastic quote for retirees, dads and sleepy people.'),
 ('SnoozeChampion',['SNOOZE BUTTON','WORLD','CHAMPION'],'Snooze Button World Champion Funny Sarcastic Morning','Snooze button world champion - funny sarcastic quote for night owls, students and late risers.'),
 ('DidNotVolunteer',['I DID NOT','VOLUNTEER','FOR THIS'],'I Did Not Volunteer For This Funny Sarcastic Saying','I did not volunteer for this - funny sarcastic quote for tired parents, coworkers and introverts.')]
rows_en=[stack(i,l,EN,'en',t,b) for i,l,t,b in V+S]
def dark_pair(a,b,lg):
    r=K.pair(a,b,lg,'dark')[0]
    r['kinds']=['tee','hoodie','hat','wrap'] if len(f'{a} & {b}')<=14 else ['tee','hoodie','wrap']
    r['products']=K.APPAREL+(['Tumbler','Water bottle','Printed baseball hat','Trucker hat'] if 'hat' in r['kinds'] else ['Tumbler','Water bottle'])
    return r
pairs_en=[dark_pair(a,b,'en') for a,b in K.PAIRS['en']]
DEV=[('ValKaffeeMorgen',['DU BIST','MEIN KAFFEE','AM MORGEN'],'Du Bist Mein Kaffee Am Morgen Lustig Valentinstag','Du bist mein Kaffee am Morgen - lustiger Spruch zum Valentinstag für Kaffee-Fans und verliebte Paare.'),
 ('ValFernbedienung',['ICH TEILE SOGAR','DIE','FERNBEDIENUNG'],'Ich Teile Sogar Die Fernbedienung Lustig Valentinstag','Ich teile sogar die Fernbedienung - lustiger Spruch zum Valentinstag für Ehepaare und Sofa-Fans.'),
 ('ValSogarMontags',['MIT DIR','SOGAR','MONTAGS'],'Mit Dir Sogar Montags Lustiger Spruch Valentinstag','Mit dir sogar montags - lustiger Liebesspruch zum Valentinstag für Paare, Verliebte und Morgenmuffel.'),
 ('ValFruehAuf',['FÜR DICH STEH','ICH SOGAR','FRÜH AUF'],'Für Dich Steh Ich Sogar Früh Auf Lustig Valentinstag','Für dich steh ich sogar früh auf - lustiger Spruch zum Valentinstag für Langschläfer und Paare.'),
 ('GeduldUrlaub',['MEINE','GEDULD','IST IM URLAUB'],'Meine Geduld Ist Im Urlaub Lustiger Sarkastischer Spruch','Meine Geduld ist im Urlaub - lustiger Spruch für gestresste Mamas, Lehrer und Kollegen.'),
 ('AllesImGriff',['ICH HAB','ALLES IM GRIFF','FAST'],'Ich Hab Alles Im Griff Fast Lustiger Spruch Chaos','Ich hab alles im Griff, fast - lustiger Spruch für Chaoten, Eltern und gestresste Kollegen.'),
 ('FeierabendWort',['FEIERABEND','IST MEIN','LIEBLINGSWORT'],'Feierabend Ist Mein Lieblingswort Lustiger Spruch Büro','Feierabend ist mein Lieblingswort - lustiger Spruch für Kollegen, Handwerker und Büro-Helden.'),
 ('DenkeMorgen',['ICH DENK','DRÜBER NACH','MORGEN'],'Ich Denk Drüber Nach Morgen Lustiger Spruch Aufschieber','Ich denk drüber nach, morgen - lustiger Spruch für Aufschieber, Träumer und entspannte Kollegen.')]
rows_l=[stack(i,l,DE,'de',t,b) for i,l,t,b in DEV]
rows_l+=[stack('ValCrepeFR',['TU ES','LA CONFITURE','DE MA CRÊPE'],['.fr'],'fr','Tu Es La Confiture De Ma Crêpe Humour Saint Valentin','Tu es la confiture de ma crêpe - phrase drôle pour la Saint-Valentin, pour couples gourmands.'),
 stack('ValLasagnaIT',['SEI IL RAGÙ','DELLA MIA','LASAGNA'],['.it'],'it','Sei Il Ragù Della Mia Lasagna Divertente San Valentino','Sei il ragù della mia lasagna - frase divertente per San Valentino, per coppie golose.'),
 stack('ValChurrosES',['ERES EL','CHOCOLATE DE','MIS CHURROS'],['.es'],'es','Eres El Chocolate De Mis Churros Divertido San Valentín','Eres el chocolate de mis churros - frase divertida para San Valentín, para parejas golosas.')]
for lg in ('de','fr','it','es'): rows_l+=[dark_pair(a,b,lg) for a,b in K.PAIRS[lg]]
bd=[]
for y in range(2000,2009):
    for lg in ('de','fr','it','es'): bd+=K.birthday(y,lg,'light')
bk,_=K.dedupe(bd,wdb); rows_l+=bk
for n,rs in (('LA',rows_en),('LP',pairs_en),('LB',rows_l)):
    keep,drop=K.dedupe(rs,wdb); ids=[r['id'] for r in keep]; assert len(ids)==len(set(ids))
    print(n,len(rs),'keep',len(keep),'drop',[d['id'] for d in drop]); K.save(keep,f'/tmp/kt/lean/{n}.json')
