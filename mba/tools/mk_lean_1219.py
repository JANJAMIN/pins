# 19.12.: Lean MBAQ - Karneval (saisonplan_2027 1, hell+dunkel) + Sarkasmus EN/DE (dunkel) + Minimal Ein-Wort EN hell+dunkel (Timeless verkauft); Basis mk_lean_1218
import sys, json, os, re
sys.path.insert(0,'/tmp/kt/kit'); import lean_kit as K
wdb=[x for l in open('/tmp/kt/wdb.txt').read().splitlines() for x in l.split(' | ') if x]
src=open('/home/claude/pins/mba/tools/mk_lean.py').read()
exec(src[src.index('def stack'):src.index('EN=K.ALL')])
src15=open('/home/claude/pins/mba/tools/mk_lean_1215.py').read()
exec(src15[src15.index('KB2={'):src15.index('KA=[')])
EN=K.ALL; UKUS=['.com','.co.uk']; MK={'de':['.de'],'en':EN,'fr':['.fr'],'it':['.it'],'es':['.es']}
rows=[]
KA=[('de','KarnPapaJeck',['DER PAPA','IST HEUT','JECK'],'Der Papa Ist Heut Jeck Lustig Karneval Fasching Familie','Der Papa ist heut jeck'),
 ('de','KarnMamaJeck',['DIE MAMA','IST HEUT','JECK'],'Die Mama Ist Heut Jeck Lustig Karneval Fasching Familie','Die Mama ist heut jeck'),
 ('de','KarnErstJeckDannMuede',['ERST JECK','DANN','MÜDE'],'Erst Jeck Dann Müde Lustig Karneval Fasching Rosenmontag','Erst jeck, dann müde'),
 ('de','KarnFuenfteJahreszeitLaeuft',['FÜNFTE','JAHRESZEIT','LÄUFT'],'Fünfte Jahreszeit Läuft Lustig Karneval Fasching Narr','Fünfte Jahreszeit läuft'),
 ('en','CarnFollowMeParade',['FOLLOW ME','TO THE','PARADE'],'Follow Me To The Parade Funny Carnival Mardi Gras Party','Follow me to the parade'),
 ('fr','CarnaConfettisCheveux',['CONFETTIS','DANS LES','CHEVEUX'],'Confettis Dans Les Cheveux Drôle Carnaval Fête Défilé','Confettis dans les cheveux'),
 ('it','CarneCoriandoliCapelli',['CORIANDOLI','NEI','CAPELLI'],'Coriandoli Nei Capelli Divertente Carnevale Festa Sfilata','Coriandoli nei capelli'),
 ('es','CarnaConfetiPelo',['CONFETI','EN EL','PELO'],'Confeti En El Pelo Divertido Carnaval Fiesta Desfile','Confeti en el pelo')]
for lang,i,l,t,s in KA:
    for sh in ('dark','light'):
        r=stack(i+(' H' if sh=='light' else ''),l,MK[lang] if lang!='en' else UKUS,lang,t,s+' - '+KB2[lang].split('. ')[1],sh)
        r['b2']=KB2[lang]; r['desc']=KDS[lang].format(s=s); rows.append(K.check_row(r))
S=[('FluentSideEye',['FLUENT IN','SIDE','EYE'],'Fluent In Side Eye Funny Sarcastic Attitude Humor','Fluent in side eye - funny sarcastic quote for moody teens, coworkers and unimpressed friends.'),
 ('TalkAboutMyDog',['WILL TALK','ABOUT MY DOG','FOR HOURS'],'Will Talk About My Dog For Hours Funny Pet Owner Humor','Will talk about my dog for hours - funny sarcastic quote for proud dog moms and dog dads.'),
 ('OutOfOfficeHead',['OUT OF OFFICE','IN MY','HEAD'],'Out Of Office In My Head Funny Sarcastic Work Humor','Out of office in my head - funny sarcastic quote for coworkers, daydreamers and tired workers.'),
 ('OpinionsAboutFonts',['I HAVE OPINIONS','ABOUT','FONTS'],'I Have Opinions About Fonts Funny Designer Nerd Humor','I have opinions about fonts - funny sarcastic quote for graphic designers and typography nerds.'),
 ('EnergyEfficient',['NOT LAZY','JUST ENERGY','EFFICIENT'],'Not Lazy Just Energy Efficient Funny Sarcastic Humor','Not lazy, just energy efficient - funny sarcastic quote for nappers, students and couch lovers.'),
 ('DoingMyBestIsh',['DOING','MY BEST','ISH'],'Doing My Best Ish Funny Sarcastic Everyday Humor','Doing my best, ish - funny sarcastic quote for busy parents, students and honest people.')]
DEV=[('NichtFaulSparsam',['ICH BIN','NICHT FAUL','NUR SPARSAM'],'Ich Bin Nicht Faul Nur Sparsam Lustiger Spruch Humor','Ich bin nicht faul, nur sparsam - lustiger Spruch für Sofahelden, Schüler und Wochenendfans.'),
 ('KaffeeZuerstFragen',['KAFFEE ZUERST','FRAGEN','SPÄTER'],'Kaffee Zuerst Fragen Später Lustiger Spruch Morgenmuffel','Kaffee zuerst, Fragen später - lustiger Spruch für Morgenmuffel, Kollegen und Kaffeefans.'),
 ('HeuteNurDeko',['HEUTE','NUR','DEKO'],'Heute Nur Deko Lustiger Spruch Faul Büro Humor','Heute nur Deko - lustiger Spruch für Kollegen, Feiernde und alle, die heute nichts tun.'),
 ('LauneLaedtNoch',['MEINE','LAUNE','LÄDT NOCH'],'Meine Laune Lädt Noch Lustiger Spruch Morgenmuffel','Meine Laune lädt noch - lustiger Spruch für Morgenmuffel, Langschläfer und Kollegen im Büro.')]
rows+=[stack(i,l,EN,'en',t,b) for i,l,t,b in S]+[stack(i,l,['.de'],'de',t,b) for i,l,t,b in DEV]
ME=[('Softhearted','softhearted','Softhearted Minimal Aesthetic Word Kind Gentle Soul','kind hearts, gentle souls and caring friends'),
 ('Homebody','homebody','Homebody Minimal Aesthetic Word Cozy Introvert','cozy nights, introverts and slow weekends'),
 ('Sunseeker','sunseeker','Sunseeker Minimal Aesthetic Word Summer Beach','beach days, summer lovers and travelers'),
 ('Steadfast','steadfast','Steadfast Minimal Aesthetic Word Strong Loyal','loyal friends, strong hearts and steady souls'),
 ('Wildhearted','wildhearted','Wildhearted Minimal Aesthetic Word Free Spirit','free spirits, adventurers and nature lovers'),
 ('Candid','candid','Candid Minimal Aesthetic Word Honest Real','honest people, real talk and genuine friends'),
 ('Tender','tender','Tender Minimal Aesthetic Word Soft Gentle','soft hearts, gentle days and quiet love'),
 ('Curious','curious','Curious Minimal Aesthetic Word Explorer Mind','curious minds, readers and lifelong learners'),
 ('Bookish','bookish','Bookish Minimal Aesthetic Word Reader Library','readers, book clubs and library lovers'),
 ('Lionhearted','lionhearted','Lionhearted Minimal Aesthetic Word Brave Strong','brave hearts, strong women and bold souls'),
 ('Starlit','starlit','Starlit Minimal Aesthetic Word Night Sky Dreamer','stargazers, night owls and dreamers'),
 ('Seasoned','seasoned','Seasoned Minimal Aesthetic Word Classic Experienced','experienced pros, birthdays and seasoned cooks'),
 ('Wholehearted','wholehearted','Wholehearted Minimal Aesthetic Word Love Kind','big hearts, warm souls and loving friends'),
 ('Lighthearted','lighthearted','Lighthearted Minimal Aesthetic Word Happy Joy','happy people, good vibes and sunny days'),
 ('Earthbound','earthbound','Earthbound Minimal Aesthetic Word Nature Grounded','nature lovers, gardeners and grounded souls'),
 ('Seaside','seaside','Seaside Minimal Aesthetic Word Ocean Coastal','coastal living, beach towns and ocean lovers')]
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
os.makedirs('/tmp/kt/lean19',exist_ok=True); K.save(keep,'/tmp/kt/lean19/L19.json')
