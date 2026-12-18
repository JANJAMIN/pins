# 18.12.: Lean MBAQ - Karneval (saisonplan_2027 1, hell+dunkel) + Sarkasmus EN/DE (dunkel); Basis mk_lean_1216
import sys, json, os, re
sys.path.insert(0,'/tmp/kt/kit'); import lean_kit as K
wdb=[x for l in open('/tmp/kt/wdb.txt').read().splitlines() for x in l.split(' | ') if x]
src=open('/home/claude/pins/mba/tools/mk_lean.py').read()
exec(src[src.index('def stack'):src.index('EN=K.ALL')])
src15=open('/home/claude/pins/mba/tools/mk_lean_1215.py').read()
exec(src15[src15.index('KB2={'):src15.index('KA=[')])
EN=K.ALL; UKUS=['.com','.co.uk']; MK={'de':['.de'],'en':EN,'fr':['.fr'],'it':['.it'],'es':['.es']}
rows=[]
# KARNEVAL saisonplan_2027 (1), hell + dunkel
KA=[('de','KarnSchminkeHaelt',['SCHMINKE','HÄLT BIS','ASCHERMITTWOCH'],'Schminke Hält Bis Aschermittwoch Lustig Karneval Fasching','Schminke hält bis Aschermittwoch'),
 ('de','KarnStimmeWeg',['STIMME WEG','LAUNE','BLEIBT'],'Stimme Weg Laune Bleibt Lustig Karneval Jeck Rosenmontag','Stimme weg, Laune bleibt'),
 ('de','KarnOmaJeck',['DIE OMA','IST HEUT','JECK'],'Die Oma Ist Heut Jeck Lustig Karneval Fasching Familie','Die Oma ist heut jeck'),
 ('de','KarnKonfettiTasche',['KONFETTI','IN JEDER','TASCHE'],'Konfetti In Jeder Tasche Lustig Karneval Fasching Narr','Konfetti in jeder Tasche'),
 ('en','CarnBeadsBeforeBreakfast',['BEADS','BEFORE','BREAKFAST'],'Beads Before Breakfast Funny Carnival Mardi Gras Parade','Beads before breakfast'),
 ('fr','CarnaToujoursDeguise',['TOUJOURS','DÉGUISÉ','JAMAIS FATIGUÉ'],'Toujours Déguisé Jamais Fatigué Drôle Carnaval Fête','Toujours déguisé, jamais fatigué'),
 ('it','CarneMascheraPronta',['LA MASCHERA','È PRONTA','IO NO'],'La Maschera È Pronta Io No Divertente Carnevale Festa','La maschera è pronta, io no'),
 ('es','CarnaComparsaFamilia',['MI COMPARSA','ES','MI FAMILIA'],'Mi Comparsa Es Familia Divertido Carnaval Fiesta Desfile','Mi comparsa es mi familia')]
for lang,i,l,t,s in KA:
    for sh in ('dark','light'):
        r=stack(i+(' H' if sh=='light' else ''),l,MK[lang] if lang!='en' else UKUS,lang,t,s+' - '+KB2[lang].split('. ')[1],sh)
        r['b2']=KB2[lang]; r['desc']=KDS[lang].format(s=s); rows.append(K.check_row(r))
# Sarkasmus EN (alle 6) + DE, dunkel
S=[('ProfessionalNodder',['PROFESSIONAL','NODDER','IN MEETINGS'],'Professional Nodder In Meetings Funny Sarcastic Office Humor','Professional nodder in meetings - funny sarcastic quote for coworkers, interns and office life.'),
 ('MildlyCaffeinated',['MILDLY','CAFFEINATED','HEAVILY TIRED'],'Mildly Caffeinated Heavily Tired Funny Sarcastic Coffee','Mildly caffeinated, heavily tired - funny sarcastic quote for coffee lovers and tired parents.'),
 ('ReadTheRoomLater',['I WILL READ','THE ROOM','LATER'],'I Will Read The Room Later Funny Sarcastic Awkward Humor','I will read the room later - funny sarcastic quote for awkward friends and party people.'),
 ('PlanningNextNap',['CURRENTLY','PLANNING','MY NEXT NAP'],'Currently Planning My Next Nap Funny Sarcastic Lazy Humor','Currently planning my next nap - funny sarcastic quote for nappers, students and lazy weekends.'),
 ('QuietLoudThoughts',['QUIET PERSON','VERY LOUD','THOUGHTS'],'Quiet Person Very Loud Thoughts Funny Sarcastic Introvert','Quiet person, very loud thoughts - funny sarcastic quote for introverts and daydreamers.'),
 ('TriedThatCounts',['I TRIED','THAT COUNTS','RIGHT'],'I Tried That Counts Right Funny Sarcastic Everyday Humor','I tried, that counts, right - funny sarcastic quote for students, parents and busy people.')]
DEV=[('GeduldAusverkauft',['GEDULD','IST HEUTE','AUSVERKAUFT'],'Geduld Ist Heute Ausverkauft Lustiger Spruch Büro Humor','Geduld ist heute ausverkauft - lustiger Spruch für Kollegen, Eltern und gestresste Chefs.'),
 ('MontagNichtMeinDing',['MONTAG','IST NICHT','MEIN DING'],'Montag Ist Nicht Mein Ding Lustiger Spruch Morgenmuffel','Montag ist nicht mein Ding - lustiger Spruch für Morgenmuffel, Kollegen und Wochenendfans.'),
 ('NurNochFuenfMin',['NUR NOCH','FÜNF','MINUTEN'],'Nur Noch Fünf Minuten Lustiger Spruch Langschläfer Humor','Nur noch fünf Minuten - lustiger Spruch für Langschläfer, Schüler und Morgenmuffel.'),
 ('KopfFeierabend',['IM KOPF','SCHON','FEIERABEND'],'Im Kopf Schon Feierabend Lustiger Spruch Büro Kollegen','Im Kopf schon Feierabend - lustiger Spruch für Kollegen, Azubis und alle im Büro.')]
rows+=[stack(i,l,EN,'en',t,b) for i,l,t,b in S]+[stack(i,l,['.de'],'de',t,b) for i,l,t,b in DEV]
keep,drop=K.dedupe(rows,wdb); ids=[r['id'] for r in keep]; assert len(ids)==len(set(ids))
txt={K.norm(x) for x in wdb}
for r in list(keep):
    s=K.norm(' '.join(p[0] for p in r['params']['lines'])) if r['style']=='stack' else K.norm(r['params']['words'][0])
    if s in txt: print('TEXTDUP',r['id']); keep.remove(r)
for r in keep:
    assert len(r['desc'])>=75 and len(r['title'])<=60, r['id']
    assert not re.search(r'gift|geschenk|cadeau|regalo',r['title']+r['b1']+r['b2']+r['desc'],re.I), r['id']
    if r['shade']=='dark': assert 'Ceramic mug' not in r['products'], r['id']
print(len(rows),'keep',len(keep),'drop',[d['id'] for d in drop])
os.makedirs('/tmp/kt/lean18',exist_ok=True); K.save(keep,'/tmp/kt/lean18/L18.json')
