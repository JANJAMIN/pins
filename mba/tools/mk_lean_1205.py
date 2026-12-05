import sys, json, re
sys.path.insert(0,'/tmp/kt/kit'); import lean_kit as K
wdb=[x for l in open('/tmp/kt/wdb.txt').read().splitlines() for x in l.split(' | ') if x]
src=open('/home/claude/pins/mba/tools/mk_lean.py').read()
exec(src[src.index('def stack'):src.index('EN=K.ALL')])
EN=K.ALL; DE=['.de']
V=[('ValSnackDrawer',['YOU CAN','RAID MY','SNACK DRAWER'],'You Can Raid My Snack Drawer Funny Valentines Day','You can raid my snack drawer - funny Valentines Day quote for foodie couples and snack lovers.'),
 ('ValSongRepeat',['YOU ARE MY','FAVORITE','SONG ON REPEAT'],'You Are My Favorite Song On Repeat Cute Valentines','You are my favorite song on repeat - cute Valentines Day quote for music lovers and couples.'),
 ('ValCampingBuddy',['MY FAVORITE','CAMPING','BUDDY'],'My Favorite Camping Buddy Funny Outdoor Valentines Day','My favorite camping buddy - funny Valentines Day quote for camper couples and outdoor lovers.'),
 ('ValLeftovers',['I SAVED YOU','THE','LEFTOVERS'],'I Saved You The Leftovers Funny Valentines Day Couple','I saved you the leftovers - funny Valentines Day quote for married couples and hungry partners.'),
 ('ValCouchAndYou',['MY HEART','BELONGS TO','THE COUCH AND YOU'],'My Heart Belongs To The Couch And You Funny Valentines','My heart belongs to the couch and you - funny Valentines Day quote for homebodies and couples.'),
 ('ValFishingPartner',['MY FAVORITE','FISHING','PARTNER'],'My Favorite Fishing Partner Funny Valentines Day Angler','My favorite fishing partner - funny Valentines Day quote for angler couples and lake lovers.'),
 ('ValFirstSnack',['SOULMATES','SINCE THE','FIRST SNACK'],'Soulmates Since The First Snack Funny Valentines Day','Soulmates since the first snack - funny Valentines Day quote for foodie couples and best friends.'),
 ('ValGardenPartner',['MY FAVORITE','GARDENING','PARTNER'],'My Favorite Gardening Partner Cute Valentines Day','My favorite gardening partner - cute Valentines Day quote for gardener couples and plant lovers.'),
 ('ValCrossword',['YOU ARE','MY','CROSSWORD BUDDY'],'You Are My Crossword Buddy Cute Valentines Day Puzzle','You are my crossword buddy - cute Valentines Day quote for puzzle lovers, retirees and couples.'),
 ('ValDancePartner',['MY FAVORITE','DANCE','PARTNER'],'My Favorite Dance Partner Cute Valentines Day Couple','My favorite dance partner - cute Valentines Day quote for dancing couples, salsa and ballroom fans.'),
 ('ValBiggerHalf',['YOU CAN HAVE','THE BIGGER','HALF'],'You Can Have The Bigger Half Funny Valentines Day Love','You can have the bigger half - funny Valentines Day quote for pizza lovers and sharing couples.'),
 ('ValBingeBuddy',['MY FAVORITE','BINGE WATCH','BUDDY'],'My Favorite Binge Watch Buddy Funny Valentines Day','My favorite binge watch buddy - funny Valentines Day quote for movie night couples and homebodies.')]
S=[('NapVacation',['I NEED','A NAP AND','A VACATION'],'I Need A Nap And A Vacation Funny Sarcastic Saying','I need a nap and a vacation - funny sarcastic quote for tired moms, teachers and coworkers.'),
 ('RunningLateUsual',['RUNNING LATE','AS','USUAL'],'Running Late As Usual Funny Sarcastic Saying Humor','Running late as usual - funny sarcastic quote for the always late friend and busy parents.'),
 ('MaybeNextWeekend',['MAYBE','NEXT','WEEKEND'],'Maybe Next Weekend Funny Sarcastic Introvert Humor','Maybe next weekend - funny sarcastic quote for introverts, homebodies and polite plan cancellers.'),
 ('CameForSnacks',['I CAME','FOR THE','SNACKS'],'I Came For The Snacks Funny Sarcastic Party Humor','I came for the snacks - funny sarcastic quote for foodies, party guests and hungry introverts.'),
 ('Overpacker',['CERTIFIED','PROFESSIONAL','OVERPACKER'],'Certified Professional Overpacker Funny Travel Humor','Certified professional overpacker - funny sarcastic quote for travelers, moms and vacation lovers.'),
 ('SurvivedMeeting',['I SURVIVED','ANOTHER','MEETING'],'I Survived Another Meeting Funny Sarcastic Office Humor','I survived another meeting - funny sarcastic quote for office workers, managers and coworkers.'),
 ('BedCalling',['MY BED','IS CALLING','AND I MUST GO'],'My Bed Is Calling And I Must Go Funny Sarcastic Nap','My bed is calling and I must go - funny sarcastic quote for nap lovers and tired night owls.'),
 ('HumanTired',['HUMAN','BEING','TIRED'],'Human Being Tired Funny Sarcastic Pun Saying Humor','Human being tired - funny sarcastic pun for exhausted parents, students and coworkers.')]
def dark_pair(a,b,lg):
    r=K.pair(a,b,lg,'dark')[0]
    r['kinds']=['tee','hoodie','hat','wrap'] if len(f'{a} & {b}')<=14 else ['tee','hoodie','wrap']
    r['products']=K.APPAREL+(['Tumbler','Water bottle','Printed baseball hat','Trucker hat'] if 'hat' in r['kinds'] else ['Tumbler','Water bottle'])
    return r
rows_en=[stack(i,l,EN,'en',t,b) for i,l,t,b in V+S]
pairs_en=[dark_pair(a,b,'en') for a,b in K.PAIRS['en']]
DEV=[('ValSchokolade',['ICH LIEB DICH','MEHR ALS','SCHOKOLADE'],'Ich Lieb Dich Mehr Als Schokolade Lustig Valentinstag','Ich lieb dich mehr als Schokolade - lustiger Spruch zum Valentinstag für Naschkatzen und Paare.'),
 ('ValHappyPlace',['DU BIST','MEIN','HAPPY PLACE'],'Du Bist Mein Happy Place Süßer Spruch Valentinstag','Du bist mein Happy Place - süßer Spruch zum Valentinstag für Verliebte, Paare und Ehepaare.'),
 ('ValRegenSchoen',['MIT DIR','IST SOGAR','REGEN SCHÖN'],'Mit Dir Ist Sogar Regen Schön Spruch Valentinstag Paar','Mit dir ist sogar Regen schön - Liebesspruch zum Valentinstag für Paare und Romantiker.'),
 ('ValLieblingspause',['DU BIST','MEINE','LIEBLINGSPAUSE'],'Du Bist Meine Lieblingspause Lustig Valentinstag','Du bist meine Lieblingspause - lustiger Spruch zum Valentinstag für Kollegen-Paare und Verliebte.'),
 ('HeuteNurSofa',['HEUTE','NUR','SOFA'],'Heute Nur Sofa Lustiger Spruch Couch Feierabend','Heute nur Sofa - lustiger Spruch für Couch-Potatoes, Feierabend-Fans und Wochenend-Liebhaber.'),
 ('NurZumEssen',['ICH BIN','NUR ZUM','ESSEN HIER'],'Ich Bin Nur Zum Essen Hier Lustiger Spruch Feier Party','Ich bin nur zum Essen hier - lustiger Spruch für Genießer, Partygäste und hungrige Familienfeiern.'),
 ('ImFlow',['NERV MICH NICHT','ICH BIN','IM FLOW'],'Nerv Mich Nicht Ich Bin Im Flow Lustiger Spruch Büro','Nerv mich nicht, ich bin im Flow - lustiger Spruch für Kreative, Programmierer und Kollegen.'),
 ('MorgenFangIchAn',['MORGEN','FANG ICH','AN'],'Morgen Fang Ich An Lustiger Spruch Aufschieber Humor','Morgen fang ich an - lustiger Spruch für Aufschieber, Diät-Starter und entspannte Lebenskünstler.')]
rows_l=[stack(i,l,DE,'de',t,b) for i,l,t,b in DEV]
rows_l+=[stack('ValRacletteFR',['TU ES','LE FROMAGE','DE MA RACLETTE'],['.fr'],'fr','Tu Es Le Fromage De Ma Raclette Humour Saint Valentin','Tu es le fromage de ma raclette - phrase drôle pour la Saint-Valentin, pour couples gourmands.'),
 stack('ValSugoIT',['SEI IL SUGO','DELLA MIA','PASTA'],['.it'],'it','Sei Il Sugo Della Mia Pasta Divertente San Valentino','Sei il sugo della mia pasta - frase divertente per San Valentino, per coppie golose e amanti della cucina.'),
 stack('ValJamonES',['ERES EL JAMÓN','DE MI','BOCADILLO'],['.es'],'es','Eres El Jamón De Mi Bocadillo Divertido San Valentín','Eres el jamón de mi bocadillo - frase divertida para San Valentín, para parejas que aman comer.')]
for n,rs in (('LA',rows_en),('LP',pairs_en),('LB',rows_l)):
    keep,drop=K.dedupe(rs,wdb); ids=[r['id'] for r in keep]; assert len(ids)==len(set(ids))
    print(n,len(rs),'keep',len(keep),'drop',[d['id'] for d in drop]); K.save(keep,f'/tmp/kt/lean5/{n}.json')
