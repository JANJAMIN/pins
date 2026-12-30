# 30.12.: Karneval (saisonplan_2027 1, hell+dunkel) + Sarkasmus EN/DE (dunkel) + Minimal Ein-Wort EN hell+dunkel
import sys, json, os, re
sys.path.insert(0,'/tmp/kt/kit'); import lean_kit as K
wdb=[x for l in open('/tmp/kt/wdb.txt').read().splitlines() for x in l.split(' | ') if x]
src=open('/home/claude/pins/mba/tools/mk_lean.py').read()
exec(src[src.index('def stack'):src.index('EN=K.ALL')])
src15=open('/home/claude/pins/mba/tools/mk_lean_1215.py').read()
exec(src15[src15.index('KB2={'):src15.index('KA=[')])
EN=K.ALL; UKUS=['.com','.co.uk']; MK={'de':['.de'],'en':EN,'fr':['.fr'],'it':['.it'],'es':['.es']}
prev=set()
rows=[]
KA=[('de','KarnSchunkelnStattJoggen',['SCHUNKELN','IST MEIN','CARDIO'],'Schunkeln Ist Mein Cardio Lustig Karneval Fasching Narr','Schunkeln ist mein Cardio'),
 ('de','KarnKamelleSammler',['PROFI','KAMELLE','SAMMLER'],'Profi Kamelle Sammler Lustig Karneval Rosenmontag Zug','Profi-Kamelle-Sammler'),
 ('de','KarnElfterElfter',['ICH ZÄHLE','DIE TAGE BIS','ROSENMONTAG'],'Ich Zähle Die Tage Bis Rosenmontag Lustig Karneval','Ich zähle die Tage bis Rosenmontag'),
 ('de','KarnNarrMitHerz',['NARR','MIT','HERZ'],'Narr Mit Herz Lustig Karneval Fasching Verein Umzug','Narr mit Herz'),
 ('de','KarnPlanBAlaaf',['MEIN PLAN','FÜR HEUTE','ALAAF'],'Mein Plan Für Heute Alaaf Lustig Karneval Köln Fasching','Mein Plan für heute: Alaaf'),
 ('de','KarnHelauGehtImmer',['HELAU','GEHT','IMMER'],'Helau Geht Immer Lustig Fasching Karneval Mainz Umzug','Helau geht immer'),
 ('en','CarnSequinsRequired',['SEQUINS','ARE','REQUIRED'],'Sequins Are Required Funny Carnival Mardi Gras Party','Sequins are required'),
 ('en','CarnParadeModeOn',['PARADE','MODE','ON'],'Parade Mode On Funny Carnival Mardi Gras Party Crew','Parade mode on'),
 ('fr','CarnaRoiDesConfettis',['ROI','DES','CONFETTIS'],'Roi Des Confettis Drôle Carnaval Fête Défilé Costume','Roi des confettis'),
 ('fr','CarnaReineDesConfettis',['REINE','DES','CONFETTIS'],'Reine Des Confettis Drôle Carnaval Fête Défilé Costume','Reine des confettis'),
 ('it','CarneReginaCoriandoli',['REGINA','DEI','CORIANDOLI'],'Regina Dei Coriandoli Divertente Carnevale Festa Sfilata','Regina dei coriandoli'),
 ('es','CarnaReyDelConfeti',['REY','DEL','CONFETI'],'Rey Del Confeti Divertido Carnaval Fiesta Comparsa','Rey del confeti')]
for lang,i,l,t,s in KA:
    for sh in ('dark','light'):
        r=stack(i+(' H' if sh=='light' else ''),l,MK[lang] if lang!='en' else UKUS,lang,t,s+' - '+KB2[lang].split('. ')[1],sh)
        r['b2']=KB2[lang]; r['desc']=KDS[lang].format(s=s); rows.append(K.check_row(r))
S=[('ResolutionPostponed',['RESOLUTION','POSTPONED','INDEFINITELY'],'Resolution Postponed Indefinitely Funny Sarcastic Humor','Resolution postponed indefinitely - funny sarcastic quote for procrastinators, coworkers and honest friends.'),
 ('NewYearSameNap',['NEW YEAR','SAME','NAP SCHEDULE'],'New Year Same Nap Schedule Funny Sarcastic Lazy Humor','New year same nap schedule - funny sarcastic quote for nap lovers, tired parents and homebodies.'),
 ('JanuaryIsLong',['JANUARY','IS A','LONG MONTH'],'January Is A Long Month Funny Sarcastic Winter Humor','January is a long month - funny sarcastic quote for coworkers, winter haters and tired teachers.'),
 ('PowerNapPro',['PROFESSIONAL','POWER','NAPPER'],'Professional Power Napper Funny Sarcastic Lazy Humor','Professional power napper - funny sarcastic quote for nap fans, students and tired dads.'),
 ('ReadyIsRelative',['READY IS A','RELATIVE','TERM'],'Ready Is A Relative Term Funny Sarcastic Late Humor','Ready is a relative term - funny sarcastic quote for late friends, busy moms and slow mornings.'),
 ('ProfessionalOverthinker',['PROFESSIONAL','OVER','THINKER'],'Professional Overthinker Funny Sarcastic Anxious Humor','Professional overthinker - funny sarcastic quote for worriers, planners and deep thinkers.'),
 ('ColdHandsWarmSnacks',['COLD HANDS','WARM','SNACKS'],'Cold Hands Warm Snacks Funny Sarcastic Winter Humor','Cold hands warm snacks - funny sarcastic quote for snack lovers, winter people and cozy nights.')]
DEV=[('VorsatzVerschoben',['VORSATZ','AUF NÄCHSTES JAHR','VERSCHOBEN'],'Vorsatz Auf Nächstes Jahr Verschoben Lustiger Spruch','Vorsatz auf nächstes Jahr verschoben - lustiger Spruch für Aufschieber, Kollegen und ehrliche Freunde.'),
 ('JanuarDauertEwig',['DER JANUAR','DAUERT','EWIG'],'Der Januar Dauert Ewig Lustiger Spruch Winter Büro Humor','Der Januar dauert ewig - lustiger Spruch für Kollegen, Wintermuffel und Morgenmuffel.'),
 ('ProfiSofaSitzer',['PROFI','SOFA','SITZER'],'Profi Sofa Sitzer Lustiger Spruch Couch Faul Humor','Profi-Sofa-Sitzer - lustiger Spruch für Couchpotatoes, Serienfans und gemütliche Sonntage.'),
 ('HeuteNurHalbMotiviert',['HEUTE NUR','HALB','MOTIVIERT'],'Heute Nur Halb Motiviert Lustiger Spruch Büro Humor','Heute nur halb motiviert - lustiger Spruch für Kollegen, Azubis und Montagsmuffel.')]
rows+=[stack(i,l,EN,'en',t,b) for i,l,t,b in S]+[stack(i,l,['.de'],'de',t,b) for i,l,t,b in DEV]
ME=[('Bravehearted','bravehearted','Bravehearted Minimal Aesthetic Word Brave Strong','brave hearts, strong women and bold dreamers'),
 ('Freshstart','fresh start','Fresh Start Minimal Aesthetic New Year Positive','new beginnings, fresh starts and positive minds'),
 ('Slowliving','slow living','Slow Living Minimal Aesthetic Calm Cozy Home','cozy homes, calm minds and quiet mornings'),
 ('Snowbound','snowbound','Snowbound Minimal Aesthetic Word Winter Cozy','winter lovers, cozy cabins and snowy days'),
 ('Fireside','fireside','Fireside Minimal Aesthetic Word Cozy Winter Cabin','cozy nights, cabin weekends and warm drinks'),
 ('Wintersoul','winter soul','Winter Soul Minimal Aesthetic Snow Cozy Calm','snow lovers, cozy souls and frosty mornings'),
 ('Goodhearted','goodhearted','Goodhearted Minimal Aesthetic Word Kind Gentle','kind souls, caring friends and gentle hearts'),
 ('Brightside','bright side','Bright Side Minimal Aesthetic Positive Happy','positive minds, sunny souls and good vibes'),
 ('Undaunted','undaunted','Undaunted Minimal Aesthetic Word Brave Strong','strong women, fearless hearts and bold dreamers'),
 ('Wholesome','wholesome','Wholesome Minimal Aesthetic Word Kind Cozy','kind hearts, cozy homes and good people'),
 ('Earnest','earnest','Earnest Minimal Aesthetic Word Honest Calm','honest hearts, true friends and calm souls')]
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
        if mw.index(k)>=10: keep.remove(r)
for r in keep:
    assert len(r['desc'])>=75 and len(r['title'])<=60, r['id']
    assert not re.search(r'gift|geschenk|cadeau|regalo',r['title']+r['b1']+r['b2']+r['desc'],re.I), r['id']
    if r['shade']=='dark': assert 'Ceramic mug' not in r['products'], r['id']
print(len(rows),'keep',len(keep),'drop',[d['id'] for d in drop],'MIN',mw[:10])
os.makedirs('/tmp/kt/lean30',exist_ok=True); K.save(keep,'/tmp/kt/lean30/L30.json')
