import sys, json
sys.path.insert(0,'/tmp/kt/kit'); import lean_kit as K
wdb=[x for l in open('/tmp/kt/wdb.txt').read().splitlines() for x in l.split(' | ') if x]
src=open('/home/claude/pins/mba/tools/mk_lean.py').read()
exec(src[src.index('def stack'):src.index('EN=K.ALL')])
EN=K.ALL
def vd(s,who='couples and true romantics'): return s
V=[('ValCutestCoPilot',['CUTEST','CO PILOT','EVER'],'Cutest Co Pilot Ever Cute Valentines Day Couple Road Trip','Cutest co pilot ever - cute Valentines Day quote for road trip couples, travel lovers and adventure partners.'),
 ('ValDogApproves',['MY DOG','APPROVES','OF YOU'],'My Dog Approves Of You Funny Valentines Day Pet Lover','My dog approves of you - funny Valentines Day quote for dog moms, dog dads and pet loving couples.'),
 ('ValNapBuddy',['OFFICIAL','NAP','BUDDY'],'Official Nap Buddy Cute Valentines Day Couple Sleepy Love','Official nap buddy - cute Valentines Day quote for sleepy couples, homebodies and lazy Sundays.'),
 ('ValOneBlanket',['WE SHARE','ONE','BLANKET'],'We Share One Blanket Cute Valentines Day Cozy Couple','We share one blanket - cute Valentines Day quote for cozy couples and cold winter nights together.'),
 ('ValSweatpantsNight',['DATE NIGHT','MEANS','SWEATPANTS'],'Date Night Means Sweatpants Funny Valentines Day Cozy','Date night means sweatpants - funny Valentines Day quote for homebody couples and movie lovers.'),
 ('ValSnoringAndAll',['STILL YOURS','SNORING','AND ALL'],'Still Yours Snoring And All Funny Valentines Day Couple','Still yours, snoring and all - funny Valentines Day quote for married couples and longtime partners.')]
S=[('OverthinkerBreak',['PROFESSIONAL','OVERTHINKER','ON BREAK'],'Professional Overthinker On Break Funny Sarcastic Humor','Professional overthinker on break - funny sarcastic quote for anxious friends, students and coworkers.'),
 ('LeftoversNaps',['POWERED BY','LEFTOVERS','AND NAPS'],'Powered By Leftovers And Naps Funny Sarcastic Lazy Humor','Powered by leftovers and naps - funny sarcastic quote for foodies, homebodies and tired parents.'),
 ('LeftBlanketForThis',['I LEFT','MY BLANKET','FOR THIS'],'I Left My Blanket For This Funny Sarcastic Homebody Humor','I left my blanket for this - funny sarcastic quote for homebodies, introverts and cozy winter people.'),
 ('AskAfterNap',['ASK ME','AFTER','MY NAP'],'Ask Me After My Nap Funny Sarcastic Sleepy Grumpy Humor','Ask me after my nap - funny sarcastic quote for nap lovers, grumpy mornings and tired coworkers.'),
 ('SocialBatteryTwo',['SOCIAL BATTERY','AT','TWO PERCENT'],'Social Battery At Two Percent Funny Sarcastic Introvert','Social battery at two percent - funny sarcastic quote for introverts, homebodies and quiet friends.')]
DEV=[('ValKuschelbeauftragt',['OFFIZIELLE','KUSCHEL','BEAUFTRAGTE'],'Offizielle Kuschelbeauftragte Lustig Valentinstag Paar','Offizielle Kuschelbeauftragte - lustiger Spruch zum Valentinstag für Freundin, Ehefrau und Kuschel-Fans.'),
 ('ValPizzaTeilen',['ICH TEILE','SOGAR MEINE','PIZZA'],'Ich Teile Sogar Meine Pizza Lustig Valentinstag Liebe','Ich teile sogar meine Pizza - lustiger Spruch zum Valentinstag für verliebte Paare und Pizza-Fans.'),
 ('ValAuchWennSchnarchst',['ICH LIEBE DICH','AUCH WENN','DU SCHNARCHST'],'Ich Liebe Dich Auch Wenn Du Schnarchst Lustig Valentinstag','Ich liebe dich, auch wenn du schnarchst - lustiger Spruch zum Valentinstag für Ehepaare und Paare.'),
 ('KurzMotiviert',['ICH WAR','KURZ','MOTIVIERT'],'Ich War Kurz Motiviert Lustiger Spruch Faul Humor Büro','Ich war kurz motiviert - lustiger Spruch für Morgenmuffel, Sofa-Fans und ehrliche Kollegen im Büro.'),
 ('AkkuLeerNichtStoeren',['AKKU LEER','BITTE','NICHT STÖREN'],'Akku Leer Bitte Nicht Stören Lustiger Spruch Müde Faul','Akku leer, bitte nicht stören - lustiger Spruch für müde Kollegen, Morgenmuffel und Feierabend-Fans.'),
 ('LauneLaedtNoch',['MEINE','LAUNE','LÄDT NOCH'],'Meine Laune Lädt Noch Lustiger Spruch Morgenmuffel Büro','Meine Laune lädt noch - lustiger Spruch für Morgenmuffel, müde Kollegen und alle vor dem ersten Kaffee.')]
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
KA=[('de','KarnKonfettiImHerzen',['KONFETTI','IM','HERZEN'],'Konfetti Im Herzen Lustig Karneval Fasching Jeck Narr'),
 ('de','KarnAlaafUeberzeugung',['ALAAF','AUS','ÜBERZEUGUNG'],'Alaaf Aus Überzeugung Lustig Karneval Fasching Köln Jeck'),
 ('de','KarnHelauDauerschleife',['HELAU','IN','DAUERSCHLEIFE'],'Helau In Dauerschleife Lustig Karneval Fasching Narren'),
 ('de','KarnKamelleKalorien',['KAMELLE','STATT','KALORIEN'],'Kamelle Statt Kalorien Lustig Karneval Fasching Zug'),
 ('de','KarnStrassenProfi',['STRASSEN','KARNEVAL','PROFI'],'Straßen Karneval Profi Lustig Fasching Rosenmontag Zug'),
 ('de','KarnSchunkelBereit',['SCHUNKEL','MODUS','AN'],'Schunkel Modus An Lustig Karneval Fasching Jeck Narren'),
 ('en','CarnGlitterMode',['GLITTER','MODE','ACTIVATED'],'Glitter Mode Activated Funny Carnival Mardi Gras Party'),
 ('en','CarnBeadCollector',['PROFESSIONAL','BEAD','COLLECTOR'],'Professional Bead Collector Funny Mardi Gras Carnival'),
 ('fr','CarnaDejaDeguise',['JE SUIS','DÉJÀ','DÉGUISÉ'],'Je Suis Déjà Déguisé Drôle Carnaval Fête Défilé Humour'),
 ('it','CarneGiaInMaschera',['SONO GIÀ','IN','MASCHERA'],'Sono Già In Maschera Divertente Carnevale Festa Sfilata'),
 ('es','CarnaDisfrazadoDeMi',['YA VOY','DISFRAZADO','DE MÍ'],'Ya Voy Disfrazado De Mí Divertido Carnaval Fiesta Desfile')]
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
import os; os.makedirs('/tmp/kt/lean9',exist_ok=True); K.save(keep,'/tmp/kt/lean9/L9.json')
