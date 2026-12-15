# 15.12.: Lean MBAQ - Gewinner-Ausbau (gewinner_2026-12-14: 2 Varsity, 4 Menschenkostuem, 8 Kartenspiele, 11 Minimal-Ein-Wort dunkel) + Karneval (saisonplan_2027 1) + Sarkasmus
import sys, json, os, re
sys.path.insert(0,'/tmp/kt/kit'); import lean_kit as K
wdb=[x for l in open('/tmp/kt/wdb.txt').read().splitlines() for x in l.split(' | ') if x]
src=open('/home/claude/pins/mba/tools/mk_lean.py').read()
exec(src[src.index('def stack'):src.index('EN=K.ALL')])
EN=K.ALL; UKUS=['.com','.co.uk']; MK={'de':['.de'],'en':EN,'fr':['.fr'],'it':['.it'],'es':['.es']}
rows=[]
# (2) VARSITY als stack (Badge-Stil gestoppt): fehlende Rollen, dunkel, .com+.co.uk
have={K.norm(x) for x in wdb}
V=[]
for sp in ['Wrestling','Theater','Hockey','Lacrosse','Volleyball','Softball','Swim','Cheer','Band']:
    for ro in ['Papa','Nana','Cousin','Brother','Sister','Grandpa','Grandma','Uncle','Aunt']:
        if not any(K.norm(f'{p}{sp} {ro}') in have for p in ('var proud ','proud ')) and K.norm(f'{sp} {ro}') not in have: V.append((sp,ro))
SPK={'Wrestling':'Mat Side, Wrestler Family','Theater':'Drama Kid, Stage Family','Hockey':'Rink Side, Game Day Fan','Lacrosse':'Field Side, Game Day Fan','Volleyball':'Court Side, Game Day Fan',
     'Softball':'Diamond Side, Game Day Fan','Swim':'Pool Side, Meet Day Fan','Cheer':'Competition Day, Team Fan','Band':'Halftime Show, Marching Fan'}
print('Varsity-Luecken',V)
V=[v for v in V if v[0] in ('Wrestling','Theater')]+[v for v in V if v[0] not in ('Wrestling','Theater')]
for sp,ro in V[:14]:
    t=f'Proud {sp} {ro} '+SPK[sp].replace(',','')
    while len(t)>60: t=' '.join(t.split()[:-1])
    s=f'Proud {sp} {ro}'
    r=stack(f'Varsity{sp}{ro}',['PROUD',sp.upper(),ro.upper()],UKUS,'en',t,f'{s} - bold varsity style typography for the loudest fan in the stands at every game, meet and show.')
    r['desc']=f'{s}. Bold sporty typography for proud family members who never miss a {sp.lower()} event. Great for game day, tournaments, senior night and season opener.'
    r['brand']='Varsity Family Studio'; rows.append(K.check_row(r))
# (4) KARNEVAL Menschenkostuem (FR 12 Verkaeufe), hell + dunkel
HC=[('fr','CarnaRobotHumain',['ROBOT','EN DÉGUISEMENT','HUMAIN'],'Robot En Déguisement Humain Drôle Carnaval Costume','Robot en déguisement humain'),
 ('fr','CarnaDinoHumain',['DINOSAURE','EN DÉGUISEMENT','HUMAIN'],'Dinosaure En Déguisement Humain Drôle Carnaval Fête','Dinosaure en déguisement humain'),
 ('fr','CarnaLicorneHumain',['LICORNE','EN DÉGUISEMENT','HUMAIN'],'Licorne En Déguisement Humain Drôle Carnaval Fête','Licorne en déguisement humain'),
 ('fr','CarnaZombieHumain',['ZOMBIE','EN DÉGUISEMENT','HUMAIN'],'Zombie En Déguisement Humain Drôle Carnaval Fête','Zombie en déguisement humain'),
 ('de','KarnMenschenkostuem',['DAS IST MEIN','MENSCHEN','KOSTÜM'],'Das Ist Mein Menschenkostüm Lustig Karneval Fasching','Das ist mein Menschenkostüm'),
 ('de','KarnAlienMenschenkostuem',['ALIEN IM','MENSCHEN','KOSTÜM'],'Alien Im Menschenkostüm Lustig Karneval Fasching Jeck','Alien im Menschenkostüm'),
 ('de','KarnRoboterMenschenkostuem',['ROBOTER IM','MENSCHEN','KOSTÜM'],'Roboter Im Menschenkostüm Lustig Karneval Fasching','Roboter im Menschenkostüm'),
 ('it','CarneCostumeUmano',['QUESTO È IL MIO','COSTUME','DA UMANO'],'Questo È Il Mio Costume Da Umano Divertente Carnevale','Questo è il mio costume da umano'),
 ('es','CarnaDisfrazHumano',['ESTE ES MI','DISFRAZ','DE HUMANO'],'Este Es Mi Disfraz De Humano Divertido Carnaval Fiesta','Este es mi disfraz de humano'),
 ('en','CarnHumanCostume',['THIS IS MY','HUMAN','COSTUME'],'This Is My Human Costume Funny Carnival Mardi Gras Alien','This is my human costume')]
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
KA=[('de','KarnKonfettiStattSchnee',['KONFETTI','STATT','SCHNEE'],'Konfetti Statt Schnee Lustig Karneval Fasching Jeck Narr','Konfetti statt Schnee'),
 ('de','KarnSchunkelnIstSport',['SCHUNKELN','IST AUCH','SPORT'],'Schunkeln Ist Auch Sport Lustig Karneval Fasching Jeck','Schunkeln ist auch Sport'),
 ('de','KarnKostuemVergessen',['KOSTÜM','VERGESSEN','EGAL'],'Kostüm Vergessen Egal Lustig Karneval Fasching Narr','Kostüm vergessen, egal'),
 ('de','KarnZugweg',['ICH STEH','AM','ZUGWEG'],'Ich Steh Am Zugweg Lustig Karneval Rosenmontag Fasching','Ich steh am Zugweg'),
 ('en','CarnParadeSnacks',['HERE FOR','THE PARADE','SNACKS'],'Here For The Parade Snacks Funny Carnival Mardi Gras','Here for the parade snacks'),
 ('fr','CarnaPretPourDefile',['PRÊT','POUR LE','DÉFILÉ'],'Prêt Pour Le Défilé Drôle Carnaval Fête Déguisement','Prêt pour le défilé'),
 ('it','CarneProntoSfilata',['PRONTO','PER LA','SFILATA'],'Pronto Per La Sfilata Divertente Carnevale Festa Maschera','Pronto per la sfilata'),
 ('es','CarnaListoDesfile',['LISTO','PARA EL','DESFILE'],'Listo Para El Desfile Divertido Carnaval Fiesta Disfraz','Listo para el desfile')]
for lang,i,l,t,s in HC+KA:
    for sh in ('dark','light'):
        r=stack(i+(' H' if sh=='light' else ''),l,MK[lang] if lang!='en' else UKUS,lang,t,s+' - '+KB2[lang].split('. ')[1],sh)
        r['b2']=KB2[lang]; r['desc']=KDS[lang].format(s=s); rows.append(K.check_row(r))
# (8) KARTENSPIELE Kann-nicht, dunkel + hell
for lg,L in {'de':['Schafkopf','Rommé','Skat','Doppelkopf'],'it':['scopa','briscola','burraco'],'es':['tute','chinchón','mus'],'fr':['coinche','belote','tarot']}.items():
    for x in L:
        rows+=K.cant(x,lg,'dark')+K.cant(x,lg,'light')
# Sarkasmus EN (alle 6) + DE, dunkel
S=[('ShortcutLonger',['I TOOK','A SHORTCUT','IT WAS LONGER'],'I Took A Shortcut It Was Longer Funny Sarcastic Humor','I took a shortcut, it was longer - funny sarcastic quote for drivers, hikers, dads and anyone with a bad sense of direction.'),
 ('FiveMoreMinutes',['JUST','FIVE MORE','MINUTES'],'Just Five More Minutes Funny Sarcastic Sleepy Humor','Just five more minutes - funny sarcastic quote for snooze button lovers, night owls and sleepy teens.'),
 ('SnackBreakOverdue',['MY SNACK','BREAK IS','OVERDUE'],'My Snack Break Is Overdue Funny Sarcastic Foodie Humor','My snack break is overdue - funny sarcastic quote for snack lovers, coworkers and hungry students.'),
 ('ChaosCoordinator',['FAMILY','CHAOS','MANAGER'],'Family Chaos Manager Funny Sarcastic Mom Dad Humor','Family chaos manager - funny sarcastic quote for busy moms, dads and anyone running a full house.')]
DEV=[('MontagAbgesagt',['MONTAG','WURDE','ABGESAGT'],'Montag Wurde Abgesagt Lustiger Spruch Büro Kollegen','Montag wurde abgesagt - lustiger Spruch für Kollegen, Morgenmuffel und alle, die Wochenstarts nicht mögen.'),
 ('KuchenIstGemuese',['KUCHEN','IST AUCH','GEMÜSE'],'Kuchen Ist Auch Gemüse Lustiger Spruch Naschkatze','Kuchen ist auch Gemüse - lustiger Spruch für Naschkatzen, Bäcker und alle mit Humor.'),
 ('ChefDesChaos',['CHEF','DES','CHAOS'],'Chef Des Chaos Lustiger Spruch Familie Papa Mama','Chef des Chaos - lustiger Spruch für Mama, Papa und alle, die den Familienalltag managen.')]
rows+=[stack(i,l,EN,'en',t,b) for i,l,t,b in S]+[stack(i,l,['.de'],'de',t,b) for i,l,t,b in DEV]
# (11) MINIMAL Ein-Wort EN dunkel (Timeless verkauft), ohne Tasse (Fix lean_kit-Fehler 14.12.)
ME=[('Evergreen','evergreen','Evergreen Minimal Aesthetic Word Nature Lover','nature lovers, forest walks and calm souls'),
 ('Grounded','grounded','Grounded Minimal Aesthetic Word Mindful Calm','mindful living, yoga and calm days'),
 ('Fearless','fearless','Fearless Minimal Aesthetic Word Brave Strong','brave hearts, strong women and bold dreamers'),
 ('Grateful','grateful','Grateful Minimal Aesthetic Word Thankful Positive','gratitude, thankful hearts and positive vibes'),
 ('Wanderer','wanderer','Wanderer Minimal Aesthetic Word Travel Explorer','travelers, hikers and road trip lovers'),
 ('Dreamer','dreamer','Dreamer Minimal Aesthetic Word Creative Soul','creatives, artists and big dreamers'),
 ('Kindred','kindred','Kindred Minimal Aesthetic Word Friendship Soul','best friends, kindred spirits and soul sisters'),
 ('Resilient','resilient','Resilient Minimal Aesthetic Word Strong Survivor','strong people, comebacks and fresh starts'),
 ('Ageless','ageless','Ageless Minimal Aesthetic Word Classic Style','classic style, birthdays and young at heart'),
 ('Unhurried','unhurried','Unhurried Minimal Aesthetic Word Slow Living','slow living, calm mornings and gentle days')]
for k,w,t,kw in ME:
    for r in K.minimal(k,w,t,kw,'en',('dark',)):
        r['products']=[p for p in r['products'] if p!='Ceramic mug']; r['kinds']=[k2 for k2 in r['kinds'] if k2!='mug']; rows.append(r)
keep,drop=K.dedupe(rows,wdb); ids=[r['id'] for r in keep]; assert len(ids)==len(set(ids))
txt={K.norm(x) for x in wdb}
for r in list(keep):
    s=K.norm(' '.join(p[0] for p in r['params']['lines'])) if r['style']=='stack' else K.norm(r['params']['words'][0])
    if s in txt and not r['id'].startswith('CANT'): print('TEXTDUP',r['id']); keep.remove(r)
for r in keep:
    assert len(r['desc'])>=75 and len(r['title'])<=60, r['id']
    assert not re.search(r'gift|geschenk|cadeau|regalo',r['title']+r['b1']+r['b2']+r['desc'],re.I), r['id']
print(len(rows),'keep',len(keep),'drop',[d['id'] for d in drop])
os.makedirs('/tmp/kt/lean15',exist_ok=True); K.save(keep,'/tmp/kt/lean15/L15.json')
