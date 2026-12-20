# 20.12.: Lean MBAQ - Karneval (saisonplan_2027 1, hell+dunkel) + Sarkasmus EN/DE (dunkel) + Minimal Ein-Wort EN hell+dunkel (Timeless verkauft); Basis mk_lean_1218
import sys, json, os, re
sys.path.insert(0,'/tmp/kt/kit'); import lean_kit as K
wdb=[x for l in open('/tmp/kt/wdb.txt').read().splitlines() for x in l.split(' | ') if x]
src=open('/home/claude/pins/mba/tools/mk_lean.py').read()
exec(src[src.index('def stack'):src.index('EN=K.ALL')])
src15=open('/home/claude/pins/mba/tools/mk_lean_1215.py').read()
exec(src15[src15.index('KB2={'):src15.index('KA=[')])
EN=K.ALL; UKUS=['.com','.co.uk']; MK={'de':['.de'],'en':EN,'fr':['.fr'],'it':['.it'],'es':['.es']}
rows=[]
KA=[('de','KarnNurKurzSchunkeln',['ICH WOLLT','NUR KURZ','SCHUNKELN'],'Ich Wollt Nur Kurz Schunkeln Lustig Karneval Fasching Narr','Ich wollt nur kurz schunkeln'),
 ('de','KarnKonfettiImKaffee',['KONFETTI','IM','KAFFEE'],'Konfetti Im Kaffee Lustig Karneval Fasching Rosenmontag','Konfetti im Kaffee'),
 ('de','KarnKamelleKoenigin',['DIE','KAMELLE','KÖNIGIN'],'Die Kamelle Königin Lustig Karneval Fasching Umzug','Die Kamelle-Königin'),
 ('de','KarnKamelleKoenig',['DER','KAMELLE','KÖNIG'],'Der Kamelle König Lustig Karneval Fasching Umzug','Der Kamelle-König'),
 ('en','CarnGlitterPersonality',['GLITTER IS','MY','PERSONALITY'],'Glitter Is My Personality Funny Carnival Mardi Gras Party','Glitter is my personality'),
 ('fr','CarnaRoiDuDefile',['ROI','DU','DÉFILÉ'],'Roi Du Défilé Drôle Carnaval Fête Déguisement','Roi du défilé'),
 ('it','CarneReDellaSfilata',['RE','DELLA','SFILATA'],'Re Della Sfilata Divertente Carnevale Festa Maschera','Re della sfilata'),
 ('es','CarnaReinaComparsa',['REINA','DE LA','COMPARSA'],'Reina De La Comparsa Divertido Carnaval Fiesta Disfraz','Reina de la comparsa')]
for lang,i,l,t,s in KA:
    for sh in ('dark','light'):
        r=stack(i+(' H' if sh=='light' else ''),l,MK[lang] if lang!='en' else UKUS,lang,t,s+' - '+KB2[lang].split('. ')[1],sh)
        r['b2']=KB2[lang]; r['desc']=KDS[lang].format(s=s); rows.append(K.check_row(r))
S=[('ReadyStrongWord',['READY','IS A STRONG','WORD'],'Ready Is A Strong Word Funny Sarcastic Everyday Humor','Ready is a strong word - funny sarcastic quote for late risers, students and honest friends.'),
 ('LeftoversAndHope',['RUNNING ON','LEFTOVERS','AND HOPE'],'Running On Leftovers And Hope Funny Sarcastic Humor','Running on leftovers and hope - funny sarcastic quote for busy parents, students and tired cooks.'),
 ('PlantsJudgingMe',['MY PLANTS','ARE JUDGING','ME'],'My Plants Are Judging Me Funny Plant Lover Humor','My plants are judging me - funny sarcastic quote for plant moms, gardeners and forgetful waterers.'),
 ('EmailsCanWait',['MY EMAILS','CAN','WAIT'],'My Emails Can Wait Funny Sarcastic Office Humor','My emails can wait - funny sarcastic quote for coworkers, remote workers and inbox avoiders.'),
 ('NapScheduledLater',['I HAVE A NAP','SCHEDULED','LATER'],'I Have A Nap Scheduled Later Funny Sarcastic Humor','I have a nap scheduled later - funny sarcastic quote for nappers, busy moms and tired dads.'),
 ('OverdressedCouch',['OVERDRESSED','FOR THE','COUCH'],'Overdressed For The Couch Funny Sarcastic Homebody Humor','Overdressed for the couch - funny sarcastic quote for homebodies, introverts and cozy weekends.')]
DEV=[('SofaAuchSport',['SOFA','IST AUCH','SPORT'],'Sofa Ist Auch Sport Lustiger Spruch Faulpelz Humor','Sofa ist auch Sport - lustiger Spruch für Sofahelden, Wochenendfans und gemütliche Faulpelze.'),
 ('MuedeAberMotiviert',['MÜDE','ABER','MOTIVIERT'],'Müde Aber Motiviert Lustiger Spruch Büro Humor','Müde, aber motiviert - lustiger Spruch für Kollegen, Schüler, Eltern und Morgenmuffel im Alltag.'),
 ('PlanlosGluecklich',['PLANLOS','ABER','GLÜCKLICH'],'Planlos Aber Glücklich Lustiger Spruch Humor Chaos','Planlos, aber glücklich - lustiger Spruch für Chaoten, Spontane und entspannte Wochenendfans.'),
 ('GedanklichFeierabend',['GEDANKLICH','SCHON IM','FEIERABEND'],'Gedanklich Schon Im Feierabend Lustiger Spruch Büro','Gedanklich schon im Feierabend - lustiger Spruch für Kollegen, Azubis und alle im Büroalltag.')]
rows+=[stack(i,l,EN,'en',t,b) for i,l,t,b in S]+[stack(i,l,['.de'],'de',t,b) for i,l,t,b in DEV]
ME=[('Kindred','kindred','Kindred Minimal Aesthetic Word Soul Friend','kindred spirits, best friends and old souls'),
 ('Unhurried','unhurried','Unhurried Minimal Aesthetic Word Slow Living Calm','slow living, calm mornings and quiet weekends'),
 ('Sunkissed','sunkissed','Sunkissed Minimal Aesthetic Word Summer Glow','summer glow, beach days and sunny travelers'),
 ('Evergreen','evergreen','Evergreen Minimal Aesthetic Word Forest Nature','forest walks, nature lovers and timeless style'),
 ('Homegrown','homegrown','Homegrown Minimal Aesthetic Word Garden Local','gardeners, local makers and small town pride'),
 ('Bighearted','bighearted','Bighearted Minimal Aesthetic Word Kind Generous','generous souls, caring moms and kind friends'),
 ('Driftwood','driftwood','Driftwood Minimal Aesthetic Word Coastal Beach','coastal living, beachcombers and ocean lovers'),
 ('Soulful','soulful','Soulful Minimal Aesthetic Word Music Deep','music lovers, deep thinkers and old souls'),
 ('Serene','serene','Serene Minimal Aesthetic Word Calm Peaceful','calm minds, yoga lovers and peaceful days'),
 ('Radiant','radiant','Radiant Minimal Aesthetic Word Glow Confident','confident women, bright smiles and good energy'),
 ('Wanderer','wanderer','Wanderer Minimal Aesthetic Word Travel Explorer','travelers, hikers and restless explorers'),
 ('Warmhearted','warmhearted','Warmhearted Minimal Aesthetic Word Kind Cozy','kind souls, cozy homes and caring friends'),
 ('Openhearted','openhearted','Openhearted Minimal Aesthetic Word Kind Honest','open minds, honest friends and gentle souls'),
 ('Moonlit','moonlit','Moonlit Minimal Aesthetic Word Night Dreamer','night owls, dreamers and moon lovers'),
 ('Hearthside','hearthside','Hearthside Minimal Aesthetic Word Cozy Home','cozy evenings, fireside reading and homebodies'),
 ('Stargazer','stargazer','Stargazer Minimal Aesthetic Word Night Sky','astronomy fans, campers and night sky lovers'),
 ('Quietude','quietude','Quietude Minimal Aesthetic Word Calm Peace','introverts, quiet mornings and peaceful souls'),
 ('Fearless','fearless','Fearless Minimal Aesthetic Word Brave Bold','brave girls, bold women and strong souls')]
for k,w,t,kw in ME:
    rows+=K.minimal(k,w,t,kw,'en',('light',))
    for r in K.minimal(k,w,t,kw,'en',('dark',)):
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
os.makedirs('/tmp/kt/lean20',exist_ok=True); K.save(keep,'/tmp/kt/lean20/L20.json')
