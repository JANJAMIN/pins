# 17.12.: Lean MBAQ - Karneval (saisonplan_2027 1, hell+dunkel) + Sarkasmus EN/DE (dunkel); Basis mk_lean_1216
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
KA=[('de','KarnBuetzjeVerteiler',['BÜTZJE','VERTEILER','IM DIENST'],'Bützje Verteiler Im Dienst Lustig Karneval Köln Jeck','Bützje-Verteiler im Dienst'),
 ('de','KarnElfterElfter',['NUR NOCH','EIN LIED','DANN GEH ICH'],'Nur Noch Ein Lied Dann Geh Ich Lustig Karneval Jeck','Nur noch ein Lied, dann geh ich'),
 ('de','KarnZugPlatz',['ICH STEH','HIER SEIT','SECHS UHR'],'Ich Steh Hier Seit Sechs Uhr Lustig Rosenmontag Zug','Ich steh hier seit sechs Uhr'),
 ('de','KarnKostuemIdee',['MEIN KOSTÜM','IST NOCH','IN ARBEIT'],'Mein Kostüm Ist Noch In Arbeit Lustig Karneval Fasching','Mein Kostüm ist noch in Arbeit'),
 ('en','CarnFeathersAndGlitter',['FEATHERS','GLITTER','NO REGRETS'],'Feathers Glitter No Regrets Funny Carnival Parade Party','Feathers, glitter, no regrets'),
 ('en','CarnParadeReady',['PARADE','READY','SINCE 6AM'],'Parade Ready Since 6am Funny Carnival Mardi Gras Party','Parade ready since 6am'),
 ('fr','CarnaConfettisPartout',['DES CONFETTIS','PARTOUT','ET ALORS'],'Des Confettis Partout Et Alors Drôle Carnaval Fête','Des confettis partout, et alors'),
 ('it','CarneCoriandoliOvunque',['CORIANDOLI','OVUNQUE','E VA BENE'],'Coriandoli Ovunque E Va Bene Divertente Carnevale Festa','Coriandoli ovunque e va bene'),
 ('it','CarneStelleFilanti',['STELLE FILANTI','NEI CAPELLI','DA GIOVEDÌ'],'Stelle Filanti Nei Capelli Da Giovedì Divertente Carnevale','Stelle filanti nei capelli da giovedì'),
 ('es','CarnaPurpurinaSiempre',['PURPURINA','HASTA','EN EL ALMA'],'Purpurina Hasta En El Alma Divertido Carnaval Fiesta','Purpurina hasta en el alma')]
for lang,i,l,t,s in KA:
    for sh in ('dark','light'):
        r=stack(i+(' H' if sh=='light' else ''),l,MK[lang] if lang!='en' else UKUS,lang,t,s+' - '+KB2[lang].split('. ')[1],sh)
        r['b2']=KB2[lang]; r['desc']=KDS[lang].format(s=s); rows.append(K.check_row(r))
# Sarkasmus EN (alle 6) + DE, dunkel
S=[('PeopledOut',['SORRY','I AM','PEOPLED OUT'],'Sorry I Am Peopled Out Funny Sarcastic Introvert Humor','Sorry I am peopled out - funny sarcastic quote for introverts, homebodies and tired coworkers.'),
 ('ExpertOverthinker',['CERTIFIED','EXPERT','OVERTHINKER'],'Certified Expert Overthinker Funny Sarcastic Anxious Humor','Certified expert overthinker - funny sarcastic quote for worriers, students and busy minds.'),
 ('NapQueenOnDuty',['NAP','CHAMPION','ON DUTY'],'Nap Champion On Duty Funny Sarcastic Sleepy Lazy Humor','Nap champion on duty - funny sarcastic quote for sleepy people, nappers and lazy weekends.'),
 ('ChaosCoordinator2',['HEAD OF','CHAOS','DEPARTMENT'],'Head Of Chaos Department Funny Sarcastic Mom Dad Humor','Head of chaos department - funny sarcastic quote for busy parents, teachers and team leads.'),
 ('ReplyAllSurvivor',['I SURVIVED','ANOTHER','MEETING'],'I Survived Another Meeting Funny Sarcastic Office Humor','I survived another meeting - funny sarcastic quote for coworkers, bosses and office life.'),
 ('SnackBreakPro',['WILL WORK','FOR','SNACK BREAKS'],'Will Work For Snack Breaks Funny Sarcastic Office Humor','Will work for snack breaks - funny sarcastic quote for hungry coworkers, students and snack lovers.'),
 ('AlreadyTiredTomorrow',['ALREADY TIRED','FOR','TOMORROW'],'Already Tired For Tomorrow Funny Sarcastic Sleepy Humor','Already tired for tomorrow - funny sarcastic quote for sleepy people, night owls and parents.'),
 ('PlansCancelledYay',['PLANS GOT','CANCELLED','BEST DAY EVER'],'Plans Got Cancelled Best Day Ever Funny Introvert Humor','Plans got cancelled, best day ever - funny sarcastic quote for introverts and homebodies.'),
 ('LowBatteryHuman',['LOW','BATTERY','HUMAN'],'Low Battery Human Funny Sarcastic Tired Mom Dad Humor','Low battery human - funny sarcastic quote for tired parents, students and night shift workers.'),
 ('ProfessionalWorrier',['PROFESSIONAL','WORRIER','SINCE BIRTH'],'Professional Worrier Since Birth Funny Sarcastic Humor','Professional worrier since birth - funny sarcastic quote for overthinkers and anxious friends.'),
 ('SilentlyJudging',['SILENTLY','JUDGING','YOUR PLAYLIST'],'Silently Judging Your Playlist Funny Sarcastic Music Humor','Silently judging your playlist - funny sarcastic quote for music snobs, DJs and road trips.')]
DEV=[('NichtMeinZirkus',['HEUTE','NUR','STANDBY'],'Heute Nur Standby Lustiger Spruch Müde Faulenzer','Heute nur Standby - lustiger Spruch für Müde, Faulenzer und alle mit leerem Akku.'),
 ('ChefVomChaos',['CHEF','VOM','CHAOS'],'Chef Vom Chaos Lustiger Spruch Familie Büro Humor','Chef vom Chaos - lustiger Spruch für Eltern, Kollegen und alle, die den Laden schmeißen.'),
 ('SozialerAkkuLeer',['SOZIALER','AKKU','LEER'],'Sozialer Akku Leer Lustiger Spruch Introvertiert','Sozialer Akku leer - lustiger Spruch für Introvertierte, Stubenhocker und müde Kollegen.'),
 ('BinDaWerWillWas',['BIN DA','WER WILL','WAS'],'Bin Da Wer Will Was Lustiger Spruch Kumpel Feierabend','Bin da, wer will was - lustiger Spruch für Kumpels, Kollegen und den Feierabend.')]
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
os.makedirs('/tmp/kt/lean17',exist_ok=True); K.save(keep,'/tmp/kt/lean17/L17.json')
