# 16.12.: Lean MBAQ - Gewinner-Ausbau (gewinner_2026-12-14: 2 Varsity Grandpa/Grandma weitere Sportarten, 7 Minimal-Gym Damen) + Karneval (saisonplan_2027 1) + Sarkasmus
import sys, json, os, re
sys.path.insert(0,'/tmp/kt/kit'); import lean_kit as K
wdb=[x for l in open('/tmp/kt/wdb.txt').read().splitlines() for x in l.split(' | ') if x]
src=open('/home/claude/pins/mba/tools/mk_lean.py').read()
exec(src[src.index('def stack'):src.index('EN=K.ALL')])
src15=open('/home/claude/pins/mba/tools/mk_lean_1215.py').read()
exec(src15[src15.index('KB2={'):src15.index('KA=[')])
EN=K.ALL; UKUS=['.com','.co.uk']; MK={'de':['.de'],'en':EN,'fr':['.fr'],'it':['.it'],'es':['.es']}
rows=[]
# (2) VARSITY stack: Grandpa/Grandma/Nana/Papa fuer weitere Sportarten, dunkel, .com+.co.uk
have={K.norm(x) for x in wdb}
SPK={'Wrestling':'Mat Side, Wrestler Family','Theater':'Drama Kid, Stage Family','Hockey':'Rink Side, Game Day Fan','Lacrosse':'Field Side, Game Day Fan','Volleyball':'Court Side, Game Day Fan',
     'Softball':'Diamond Side, Game Day Fan','Swim':'Pool Side, Meet Day Fan','Cheer':'Competition Day, Team Fan','Band':'Halftime Show, Marching Fan'}
V=[]
for ro in ['Grandpa','Grandma','Nana','Papa','Aunt','Uncle','Sister','Brother','Cousin']:
    for sp in SPK:
        if not any(K.norm(f'{p}{sp} {ro}') in have for p in ('var proud ','proud ','stack varsity')) and K.norm(f'{sp} {ro}') not in have and K.norm(f'Varsity{sp}{ro}') not in have: V.append((sp,ro))
print('Varsity-Luecken',len(V),V[:20])
for sp,ro in V[:16]:
    t=f'Proud {sp} {ro} '+SPK[sp].replace(',','')
    while len(t)>60: t=' '.join(t.split()[:-1])
    s=f'Proud {sp} {ro}'
    r=stack(f'Varsity{sp}{ro}',['PROUD',sp.upper(),ro.upper()],UKUS,'en',t,f'{s} - bold varsity style typography for the loudest fan in the stands at every game, meet and show.')
    r['desc']=f'{s}. Bold sporty typography for proud family members who never miss a {sp.lower()} event. Great for game day, tournaments, senior night and season opener.'
    r['brand']='Varsity Family Studio'; rows.append(K.check_row(r))
# KARNEVAL saisonplan_2027 (1), hell + dunkel
KA=[('de','KarnHelauIstGruss',['HELAU','IST AUCH','EIN GRUSS'],'Helau Ist Auch Ein Gruß Lustig Karneval Fasching Narr','Helau ist auch ein Gruß'),
 ('de','KarnKamelleProfi',['KAMELLE','SAMMEL','PROFI'],'Kamelle Sammel Profi Lustig Karneval Rosenmontag Jeck','Kamelle-Sammel-Profi'),
 ('de','KarnNurZumSchunkeln',['ICH BIN NUR','ZUM SCHUNKELN','HIER'],'Ich Bin Nur Zum Schunkeln Hier Lustig Karneval Fasching','Ich bin nur zum Schunkeln hier'),
 ('de','KarnKonfettiPflicht',['KONFETTI','IM HAAR','IST PFLICHT'],'Konfetti Im Haar Ist Pflicht Lustig Karneval Fasching','Konfetti im Haar ist Pflicht'),
 ('en','CarnBeadsCollector',['WILL TRADE','SNACKS','FOR BEADS'],'Will Trade Snacks For Beads Funny Carnival Mardi Gras','Will trade snacks for beads'),
 ('en','CarnHereForConfetti',['ONLY HERE','FOR THE','CONFETTI'],'Only Here For The Confetti Funny Carnival Mardi Gras','Only here for the confetti'),
 ('fr','CarnaDeguisementBientot',['MON DÉGUISEMENT','ARRIVE','BIENTÔT'],'Mon Déguisement Arrive Bientôt Drôle Carnaval Fête','Mon déguisement arrive bientôt'),
 ('it','CarneMascheraInRitardo',['LA MIA','MASCHERA È','IN RITARDO'],'La Mia Maschera È In Ritardo Divertente Carnevale Festa','La mia maschera è in ritardo'),
 ('es','CarnaDisfrazEnCamino',['MI DISFRAZ','ESTÁ EN','CAMINO'],'Mi Disfraz Está En Camino Divertido Carnaval Fiesta','Mi disfraz está en camino')]
for lang,i,l,t,s in KA:
    for sh in ('dark','light'):
        r=stack(i+(' H' if sh=='light' else ''),l,MK[lang] if lang!='en' else UKUS,lang,t,s+' - '+KB2[lang].split('. ')[1],sh)
        r['b2']=KB2[lang]; r['desc']=KDS[lang].format(s=s); rows.append(K.check_row(r))
# Sarkasmus EN (alle 6) + DE, dunkel
S=[('LoadingMotivation',['MOTIVATION','STILL','LOADING'],'Motivation Still Loading Funny Sarcastic Lazy Humor','Motivation still loading - funny sarcastic quote for sleepy coworkers, students and couch lovers.'),
 ('ProSnackTester',['PROFESSIONAL','SNACK','TESTER'],'Professional Snack Tester Funny Sarcastic Foodie Humor','Professional snack tester - funny sarcastic quote for snack lovers, foodies and hungry coworkers.'),
 ('RetiredFromAdulting',['RETIRED','FROM','ADULTING'],'Retired From Adulting Funny Sarcastic Grown Up Humor','Retired from adulting - funny sarcastic quote for tired grown ups, parents and students.'),
 ('PetsOverPeople',['MY PETS','ARE MY','PEOPLE'],'My Pets Are My People Funny Sarcastic Dog Cat Lover','My pets are my people - funny sarcastic quote for dog moms, cat dads and animal lovers.')]
DEV=[('KaffeeVorGespraech',['ERST KAFFEE','DANN','REDEN'],'Erst Kaffee Dann Reden Lustiger Spruch Morgenmuffel','Erst Kaffee, dann reden - lustiger Spruch für Morgenmuffel, Kollegen und Kaffeefans.'),
 ('SofaMeinFitnessstudio',['DAS SOFA','IST MEIN','STUDIO'],'Das Sofa Ist Mein Studio Lustiger Spruch Faulenzer','Das Sofa ist mein Studio - lustiger Spruch für Couch-Fans, Faulenzer und Serienjunkies.'),
 ('PlanFuerHeute',['MEIN PLAN','FÜR HEUTE','NICHTS'],'Mein Plan Für Heute Nichts Lustiger Spruch Faulenzer','Mein Plan für heute: nichts - lustiger Spruch für Faulenzer, Urlauber und alle mit freiem Tag.')]
rows+=[stack(i,l,EN,'en',t,b) for i,l,t,b in S]+[stack(i,l,['.de'],'de',t,b) for i,l,t,b in DEV]
# (7) MINIMAL Gym Damen (hell, schoene Farben laut biceps_frauen) + 4 dunkel ohne Tasse
MG=[('SquatSeason','squat season','Squat Season Minimal Aesthetic Gym Girl Workout','gym girls, leg day lovers and fitness women'),
 ('StrongEra','strong era','Strong Era Minimal Aesthetic Gym Women Lifting','strong women, lifters and gym lovers'),
 ('DeadliftDarling','deadlift darling','Deadlift Darling Minimal Aesthetic Gym Women','lifting women, powerlifters and gym girls'),
 ('RestDayRomantic','rest day romantic','Rest Day Romantic Minimal Aesthetic Gym Humor','gym girls, cozy rest days and fitness lovers'),
 ('GymBestie','gym bestie','Gym Bestie Minimal Aesthetic Workout Friends','gym friends, workout partners and best friends'),
 ('PrSeason','pr season','PR Season Minimal Aesthetic Gym Women Lifting','lifters, powerlifting women and gym lovers'),
 ('SoreToday','sore today','Sore Today Minimal Aesthetic Gym Humor Workout','gym girls, leg day survivors and fitness lovers'),
 ('PilatesPrincess','pilates princess','Pilates Princess Minimal Aesthetic Reformer Women','pilates girls, reformer lovers and yoga women'),
 ('ProteinEra','protein era','Protein Era Minimal Aesthetic Gym Girl Fitness','gym girls, meal preppers and fitness women'),
 ('HeavyLifter','heavy lifter','Heavy Lifter Minimal Aesthetic Gym Women Strength','strong women, lifters and gym lovers')]
for k,w,t,kw in MG:
    rows+=K.minimal('Gym'+k,w,t,kw,'en',('light',))
    if k in ('StrongEra','DeadliftDarling','PrSeason','HeavyLifter'):
        for r in K.minimal('Gym'+k,w,t,kw,'en',('dark',)):
            r['products']=[p for p in r['products'] if p!='Ceramic mug']; r['kinds']=[k2 for k2 in r['kinds'] if k2!='mug']; rows.append(r)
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
os.makedirs('/tmp/kt/lean16',exist_ok=True); K.save(keep,'/tmp/kt/lean16/L16.json')
