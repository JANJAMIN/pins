# 29.12. Teil b: Karneval (saisonplan_2027 1, hell+dunkel) + Sarkasmus EN/DE (dunkel) + Minimal Ein-Wort EN hell+dunkel
import sys, json, os, re
sys.path.insert(0,'/tmp/kt/kit'); import lean_kit as K
wdb=[x for l in open('/tmp/kt/wdb.txt').read().splitlines() for x in l.split(' | ') if x]
src=open('/home/claude/pins/mba/tools/mk_lean.py').read()
exec(src[src.index('def stack'):src.index('EN=K.ALL')])
src15=open('/home/claude/pins/mba/tools/mk_lean_1215.py').read()
exec(src15[src15.index('KB2={'):src15.index('KA=[')])
EN=K.ALL; UKUS=['.com','.co.uk']; MK={'de':['.de'],'en':EN,'fr':['.fr'],'it':['.it'],'es':['.es']}
prev={r['id'] for r in json.load(open('/tmp/kt/lean29/L29.json'))}
rows=[]
KA=[('de','KarnJeckSeitGeburt',['JECK','SEIT','GEBURT'],'Jeck Seit Geburt Lustig Karneval Fasching Narr Rosenmontag','Jeck seit Geburt'),
 ('de','KarnHeuteOffiziellJeck',['HEUTE','OFFIZIELL','JECK'],'Heute Offiziell Jeck Lustig Karneval Weiberfastnacht','Heute offiziell jeck'),
 ('de','KarnKostuemInDerWaesche',['MEIN KOSTÜM','IST IN DER','WÄSCHE'],'Mein Kostüm Ist In Der Wäsche Lustig Karneval Fasching','Mein Kostüm ist in der Wäsche'),
 ('en','CarnCostumeByCommittee',['COSTUME','BY','COMMITTEE'],'Costume By Committee Funny Carnival Mardi Gras Party','Costume by committee'),
 ('fr','CarnaDeguiseEtFier',['DÉGUISÉ','ET','FIER'],'Déguisé Et Fier Drôle Carnaval Fête Costume Défilé','Déguisé et fier'),
 ('it','CarneMascheratoEFelice',['MASCHERATO','E','FELICE'],'Mascherato E Felice Divertente Carnevale Festa Sfilata','Mascherato e felice'),
 ('de','KarnHauptsacheJeck',['ALAAF ODER HELAU','HAUPTSACHE','JECK'],'Alaaf Oder Helau Hauptsache Jeck Lustig Karneval Fasching','Alaaf oder Helau, Hauptsache jeck'),
 ('de','KarnMeisteKamelle',['ICH FANG','DIE MEISTEN','KAMELLE'],'Ich Fang Die Meisten Kamelle Lustig Karneval Rosenmontag','Ich fang die meisten Kamelle'),
 ('fr','CarnaPretPourDefile',['PRÊT','POUR LE','DÉFILÉ'],'Prêt Pour Le Défilé Drôle Carnaval Fête Déguisement','Prêt pour le défilé'),
 ('it','CarneAncoraInMaschera',['ANCORA','IN','MASCHERA'],'Ancora In Maschera Divertente Carnevale Festa Sfilata','Ancora in maschera'),
 ('es','CarnaComparsaLista',['MI COMPARSA','ESTÁ','LISTA'],'Mi Comparsa Está Lista Divertido Carnaval Fiesta Disfraz','Mi comparsa está lista'),
 ('es','CarnaDisfrazadaYFeliz',['DISFRAZADA','Y','FELIZ'],'Disfrazada Y Feliz Divertido Carnaval Fiesta Comparsa','Disfrazada y feliz')]
for lang,i,l,t,s in KA:
    for sh in ('dark','light'):
        r=stack(i+(' H' if sh=='light' else ''),l,MK[lang] if lang!='en' else UKUS,lang,t,s+' - '+KB2[lang].split('. ')[1],sh)
        r['b2']=KB2[lang]; r['desc']=KDS[lang].format(s=s); rows.append(K.check_row(r))
S=[('MyCouchMissesMe',['MY COUCH','MISSES','ME'],'My Couch Misses Me Funny Sarcastic Homebody Humor','My couch misses me - funny sarcastic quote for homebodies, introverts and tired coworkers.'),
 ('LowBatteryHighStandards',['LOW BATTERY','HIGH','STANDARDS'],'Low Battery High Standards Funny Sarcastic Humor','Low battery high standards - funny sarcastic quote for picky friends, moms and coworkers.'),
 ('SnackBreakOverdue',['MY SNACK BREAK','IS','OVERDUE'],'My Snack Break Is Overdue Funny Sarcastic Office Humor','My snack break is overdue - funny sarcastic quote for snack lovers, students and hungry coworkers.'),
 ('OnMyThirdCoffee',['ON MY','THIRD','COFFEE'],'On My Third Coffee Funny Sarcastic Morning Humor','On my third coffee - funny sarcastic quote for coffee lovers, nurses, teachers and early risers.'),
 ('WillWorkForWeekends',['WILL WORK','FOR','WEEKENDS'],'Will Work For Weekends Funny Sarcastic Office Humor','Will work for weekends - funny sarcastic quote for coworkers, remote workers and office teams.'),
 ('MentallyOnVacation',['MENTALLY','STILL ON','VACATION'],'Mentally Still On Vacation Funny Sarcastic Work Humor','Mentally still on vacation - funny sarcastic quote for travelers, coworkers and beach lovers.')]
DEV=[('MontagKannWarten',['MONTAG','KANN','WARTEN'],'Montag Kann Warten Lustiger Spruch Büro Humor Wochenende','Montag kann warten - lustiger Spruch für Kollegen, Morgenmuffel und alle Wochenendfans.'),
 ('KaffeeZuerstFragenSpaeter',['KAFFEE ZUERST','FRAGEN','SPÄTER'],'Kaffee Zuerst Fragen Später Lustiger Spruch Morgenmuffel','Kaffee zuerst, Fragen später - lustiger Spruch für Kaffeeliebhaber, Kollegen und Morgenmuffel.')]
rows+=[stack(i,l,EN,'en',t,b) for i,l,t,b in S]+[stack(i,l,['.de'],'de',t,b) for i,l,t,b in DEV]
ME=[('Unbothered','unbothered','Unbothered Minimal Aesthetic Word Calm Confident','calm minds, confident women and peaceful days'),
 ('Grounded','grounded','Grounded Minimal Aesthetic Word Calm Nature','yoga lovers, gardeners and calm souls'),
 ('Resilient','resilient','Resilient Minimal Aesthetic Word Strong Brave','strong women, busy moms and brave hearts'),
 ('Kindhearted','kindhearted','Kindhearted Minimal Aesthetic Word Kind Gentle','gentle souls, caring friends and kind moms'),
 ('Daydreamer','daydreamer','Daydreamer Minimal Aesthetic Word Dreamy Creative','dreamers, artists and creative minds'),
 ('Hopeful','hopeful','Hopeful Minimal Aesthetic Word New Year Positive','new beginnings, positive minds and fresh starts'),
 ('Luminous','luminous','Luminous Minimal Aesthetic Word Glow Bright','bright smiles, good energy and glowing souls'),
 ('Gracious','gracious','Gracious Minimal Aesthetic Word Elegant Kind','elegant women, kind hosts and gentle souls'),
 ('Sincere','sincere','Sincere Minimal Aesthetic Word Honest Kind','honest friends, kind souls and true hearts')]
mins=[]
for k,w,t,kw in ME:
    mins+=K.minimal(k,w,t,kw,'en',('light',))
    for r in K.minimal(k,w,t,kw,'en',('dark',)):
        r['products']=[p for p in r['products'] if p!='Ceramic mug']; r['kinds']=[k2 for k2 in r['kinds'] if k2!='mug']; mins.append(r)
rows+=mins
keep,drop=K.dedupe(rows,wdb); keep=[r for r in keep if r['id'] not in prev]
txt={K.norm(x) for x in wdb}
for r in list(keep):
    s=K.norm(' '.join(p[0] for p in r['params']['lines'])) if r['style']=='stack' else K.norm(r['params']['words'][0])
    if s in txt: print('TEXTDUP',r['id']); keep.remove(r)
# Minimal auf 6 Woerter (H+D) begrenzen
mw=[];
for r in list(keep):
    if r['id'].startswith('MIN '):
        k=r['id'].split()[1]
        if k not in mw: mw.append(k)
        if mw.index(k)>=6: keep.remove(r)
for r in keep:
    assert len(r['desc'])>=75 and len(r['title'])<=60, r['id']
    assert not re.search(r'gift|geschenk|cadeau|regalo',r['title']+r['b1']+r['b2']+r['desc'],re.I), r['id']
    if r['shade']=='dark': assert 'Ceramic mug' not in r['products'], r['id']
print(len(rows),'keep',len(keep),'drop',[d['id'] for d in drop],'MIN',mw[:6])
os.makedirs('/tmp/kt/lean29b',exist_ok=True); K.save(keep,'/tmp/kt/lean29b/L29b.json')
