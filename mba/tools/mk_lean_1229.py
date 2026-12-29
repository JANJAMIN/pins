# 29.12.: Lean MBAQ - Gewinner-Ausbau gewinner_2026-12-28 (1 Middle Child, 2 Varsity Grosseltern EN+DE, 7 Menschenkostuem, 8 Runs On UK-Gebaeck, 9 Kann-nicht ES, Introvert-Minimal) + Sarkasmus EN/DE; Basis mk_lean_1220
import sys, json, os, re
sys.path.insert(0,'/tmp/kt/kit'); import lean_kit as K
wdb=[x for l in open('/tmp/kt/wdb.txt').read().splitlines() for x in l.split(' | ') if x]
src=open('/home/claude/pins/mba/tools/mk_lean.py').read()
exec(src[src.index('def stack'):src.index('EN=K.ALL')])
src15=open('/home/claude/pins/mba/tools/mk_lean_1215.py').read()
exec(src15[src15.index('KB2={'):src15.index('KA=[')])
EN=K.ALL; UKUS=['.com','.co.uk']; MK={'de':['.de'],'en':EN,'fr':['.fr'],'it':['.it'],'es':['.es']}
rows=[]; have={K.norm(x) for x in wdb}
# (1) MIDDLE CHILD - eigene Aussagen, hell + dunkel
MCB={'en':'Funny sibling humor for the middle kid of the family - brothers, sisters, birthdays, family reunions and holidays.',
     'de':'Lustiger Geschwister-Humor für das mittlere Kind der Familie - für Bruder, Schwester, Familienfeiern und jeden Tag.',
     'fr':'Humour de frères et sœurs pour l enfant du milieu - pour les réunions de famille, anniversaires et tous les jours.',
     'it':'Umorismo tra fratelli per il figlio di mezzo - per fratelli, sorelle, feste di famiglia e tutti i giorni.',
     'es':'Humor de hermanos para el hijo del medio - para hermanos, hermanas, reuniones familiares y todos los días.'}
MC=[('en','MiddleChildProud',['PROUD','MIDDLE','CHILD'],'Proud Middle Child Funny Sibling Humor Brother Sister','Proud middle child'),
 ('en','MiddleChildClubMember',['MIDDLE CHILD','CLUB','MEMBER'],'Middle Child Club Member Funny Sibling Humor Family','Middle child club member'),
 ('en','MiddleChildSurvived',['I SURVIVED BEING','THE MIDDLE','CHILD'],'I Survived Being The Middle Child Funny Sibling Humor','I survived being the middle child'),
 ('en','MiddleChildNobodyAsked',['NOBODY ASKED','THE MIDDLE','CHILD'],'Nobody Asked The Middle Child Funny Sibling Humor','Nobody asked the middle child'),
 ('de','SandwichkindStolz',['STOLZES','SANDWICH','KIND'],'Stolzes Sandwichkind Lustig Geschwister Mittleres Kind','Stolzes Sandwichkind'),
 ('fr','EnfantDuMilieuFier',["FIER D'ÊTRE","L'ENFANT DU",'MILIEU'],'Fier D Être L Enfant Du Milieu Drôle Frère Sœur Famille',"Fier d'être l'enfant du milieu"),
 ('it','FiglioDiMezzoOrgoglioso',['ORGOGLIOSO','FIGLIO','DI MEZZO'],'Orgoglioso Figlio Di Mezzo Divertente Fratelli Famiglia','Orgoglioso figlio di mezzo'),
 ('es','HijoDelMedioOrgulloso',['ORGULLOSO','HIJO','DEL MEDIO'],'Orgulloso Hijo Del Medio Divertido Hermanos Familia','Orgulloso hijo del medio')]
MDS={'en':'{s}. Bold funny typography for the middle kid who keeps the family together. A witty sibling statement for brothers, sisters, family reunions and everyday humor.',
     'de':'{s}. Freche Typo für das mittlere Kind, das die Familie zusammenhält. Ein lustiges Geschwister-Statement für Familienfeiern, Geburtstage und jeden Tag.',
     'fr':'{s}. Typographie drôle pour l enfant du milieu qui tient la famille ensemble. Une phrase pleine d humour pour frères, sœurs et réunions de famille.',
     'it':'{s}. Tipografia divertente per il figlio di mezzo che tiene unita la famiglia. Una frase ironica per fratelli, sorelle e feste di famiglia.',
     'es':'{s}. Tipografía divertida para el hijo del medio que mantiene unida a la familia. Una frase con humor para hermanos, hermanas y reuniones familiares.'}
for lang,i,l,t,s in MC:
    for sh in ('dark','light'):
        r=stack(i+(' H' if sh=='light' else ''),l,MK[lang],lang,t,s+' - '+MCB[lang],sh)
        r['b2']=MCB[lang]; r['desc']=MDS[lang].format(s=s); r['brand']={'en':'Sibling Humor Studio','de':'Geschwister Humor Studio'}.get(lang,r['brand']); rows.append(K.check_row(r))
# (2) VARSITY GROSSELTERN EN (dunkel, .com+.co.uk) - nur echte Luecken
SPK={'Basketball':'Court Side, Game Day Fan','Volleyball':'Court Side, Game Day Fan','Gymnastics':'Meet Day, Gym Family','Choir':'Concert Night, Music Family',
     'Wrestling':'Mat Side, Wrestler Family','Cross Country':'Race Day, Runner Family','Track':'Meet Day, Runner Family','Diving':'Pool Side, Meet Day Fan',
     'Water Polo':'Pool Side, Game Day Fan','Field Hockey':'Turf Side, Game Day Fan','Bowling':'Lane Side, League Night','Tennis':'Court Side, Match Day Fan',
     'Golf':'Course Side, Tournament Fan','Rugby':'Pitch Side, Match Day Fan','Drumline':'Halftime Show, Marching Fan','Orchestra':'Concert Night, Music Family','Dance':'Recital Day, Dance Family'}
V=[]
for sp in SPK:
    for ro in ['Grandpa','Grandma','Nana','Papa']:
        if not any(K.norm(f'{p}{sp} {ro}') in have for p in ('var proud ','proud ')) and K.norm(f'Varsity{sp}{ro}') not in have and K.norm(f'stack varsity{sp.replace(" ","")}{ro}') not in have: V.append((sp,ro))
print('Varsity-Luecken',len(V),V)
for sp,ro in V[:14]:
    t=f'Proud {sp} {ro} '+SPK[sp].replace(',','')
    while len(t)>60: t=' '.join(t.split()[:-1])
    s=f'Proud {sp} {ro}'
    r=stack(f'Varsity{sp.replace(" ","")}{ro}',['PROUD',sp.upper(),ro.upper()],UKUS,'en',t,f'{s} - bold varsity style typography for the loudest fan in the stands at every game, meet and show.')
    r['desc']=f'{s}. Bold sporty typography for proud grandparents who never miss a {sp.lower()} event. Great for game day, tournaments, senior night and season opener.'
    r['brand']='Varsity Family Studio'; rows.append(K.check_row(r))
# DE Stolzer Opa / Stolze Oma (dunkel, .de)
DSP=[('Handball','Handball'),('Fussball','Fußball'),('Turnen','Turn'),('Ringen','Ringer'),('Volleyball','Volleyball')]
for k,sp in DSP:
    for ro,adj in (('Opa','STOLZER'),('Oma','STOLZE')):
        s=f'{adj.title()} {sp} {ro}'
        r=stack(f'StolzOpaOma{k}{ro}',[adj,sp.upper(),ro.upper()],['.de'],'de',f'{s} Lustig Verein Spieltag Enkel Fan',f'{s} - kräftige Vereins-Typo für Großeltern, die kein Spiel und keinen Wettkampf der Enkel verpassen.')
        r['desc']=f'{s}. Sportliche Typo im Vereinsstil für stolze Großeltern am Spielfeldrand. Für Spieltag, Turnier, Wettkampf und jeden Besuch in der Halle.'
        r['brand']='Vereinsfamilie Studio'; rows.append(K.check_row(r))
# (7) KOSTUEM 'Deguisement humain' - weitere eigene Wesen, hell + dunkel (Karneval-Fenster bis 15.01.)
HC=[('fr','CarnaFantomeHumain',['FANTÔME','EN DÉGUISEMENT','HUMAIN'],'Fantôme En Déguisement Humain Drôle Carnaval Fête','Fantôme en déguisement humain'),
 ('fr','CarnaSireneHumain',['SIRÈNE','EN DÉGUISEMENT','HUMAIN'],'Sirène En Déguisement Humain Drôle Carnaval Fête','Sirène en déguisement humain'),
 ('fr','CarnaVampireHumain',['VAMPIRE','EN DÉGUISEMENT','HUMAIN'],'Vampire En Déguisement Humain Drôle Carnaval Fête','Vampire en déguisement humain'),
 ('fr','CarnaDragonHumain',['DRAGON','EN DÉGUISEMENT','HUMAIN'],'Dragon En Déguisement Humain Drôle Carnaval Fête','Dragon en déguisement humain'),
 ('de','KarnGespenstMenschenkostuem',['GESPENST IM','MENSCHEN','KOSTÜM'],'Gespenst Im Menschenkostüm Lustig Karneval Fasching','Gespenst im Menschenkostüm'),
 ('de','KarnEinhornMenschenkostuem',['EINHORN IM','MENSCHEN','KOSTÜM'],'Einhorn Im Menschenkostüm Lustig Karneval Fasching','Einhorn im Menschenkostüm'),
 ('de','KarnVampirMenschenkostuem',['VAMPIR IM','MENSCHEN','KOSTÜM'],'Vampir Im Menschenkostüm Lustig Karneval Fasching','Vampir im Menschenkostüm'),
 ('it','CarneFantasmaUmano',['FANTASMA','IN COSTUME','DA UMANO'],'Fantasma In Costume Da Umano Divertente Carnevale','Fantasma in costume da umano'),
 ('it','CarneVampiroUmano',['VAMPIRO','IN COSTUME','DA UMANO'],'Vampiro In Costume Da Umano Divertente Carnevale','Vampiro in costume da umano'),
 ('es','CarnaFantasmaHumano',['FANTASMA','CON DISFRAZ','DE HUMANO'],'Fantasma Con Disfraz De Humano Divertido Carnaval','Fantasma con disfraz de humano'),
 ('es','CarnaVampiroHumano',['VAMPIRO','CON DISFRAZ','DE HUMANO'],'Vampiro Con Disfraz De Humano Divertido Carnaval','Vampiro con disfraz de humano')]
for lang,i,l,t,s in HC:
    for sh in ('dark','light'):
        r=stack(i+(' H' if sh=='light' else ''),l,MK[lang],lang,t,s+' - '+KB2[lang].split('. ')[1],sh)
        r['b2']=KB2[lang]; r['desc']=KDS[lang].format(s=s); rows.append(K.check_row(r))
# (8) RUNS ON UK-Gebaeck (dunkel, .co.uk + .com)
RU=[('RunsOnFlapjacks',['RUNS','ON','FLAPJACKS'],'Runs On Flapjacks Funny British Baking Tea Time','Runs on flapjacks'),
 ('RunsOnTeaAndToast',['RUNS ON','TEA AND','TOAST'],'Runs On Tea And Toast Funny British Breakfast Humor','Runs on tea and toast'),
 ('RunsOnCustardCreams',['RUNS ON','CUSTARD','CREAMS'],'Runs On Custard Creams Funny British Biscuit Humor','Runs on custard creams'),
 ('RunsOnDigestives',['RUNS','ON','DIGESTIVES'],'Runs On Digestives Funny British Biscuit Tea Break','Runs on digestives'),
 ('RunsOnShortbread',['RUNS','ON','SHORTBREAD'],'Runs On Shortbread Funny Scottish Baking Tea Time','Runs on shortbread')]
for i,l,t,s in RU:
    r=stack(i,l,['.co.uk','.com'],'en',t,s+' - funny British baking humor for tea lovers, biscuit dunkers and bake off fans.')
    r['desc']=f'{s}. Bold funny typography for tea time fans, biscuit dunkers and home bakers. A cheeky British statement for elevenses, tea breaks and cozy afternoons.'; rows.append(K.check_row(r))
# (9) KANN-NICHT ES (dunkel + hell)
for x in ['aquagym','running','bachata','zumba_x','yoga','senderismo','escalada','surf']:
    if x.endswith('_x'): continue
    for sh in ('dark','light'): rows+=K.cant(x,'es',sh)
# Introvert-Minimal (dunkel, alle 6, ohne Tasse)
ME=[('IndoorEnthusiast','indoor enthusiast','Indoor Enthusiast Minimal Aesthetic Introvert Homebody','introverts, homebodies and cozy weekends'),
 ('PartyOfOne','party of one','Party Of One Minimal Aesthetic Introvert Quiet','introverts, solo travelers and quiet souls'),
 ('SociallyBooked','socially booked','Socially Booked Minimal Aesthetic Introvert Humor','introverts, busy minds and quiet weekends'),
 ('RechargingAlone','recharging alone','Recharging Alone Minimal Aesthetic Introvert Calm','introverts, quiet nights and slow mornings'),
 ('ProfessionalHermit','professional hermit','Professional Hermit Minimal Aesthetic Introvert','homebodies, book lovers and quiet souls'),
 ('QuietCorner','quiet corner','Quiet Corner Minimal Aesthetic Introvert Reader','readers, introverts and cozy cafe lovers')]
for k,w,t,kw in ME:
    for r in K.minimal(k,w,t,kw,'en',('dark',)):
        r['products']=[p for p in r['products'] if p!='Ceramic mug']; r['kinds']=[k2 for k2 in r['kinds'] if k2!='mug']; rows.append(r)
# Sarkasmus EN (alle 6) + DE (dunkel)
S=[('NewYearSameCoffee',['NEW YEAR','SAME','COFFEE'],'New Year Same Coffee Funny Sarcastic Morning Humor','New year same coffee - funny sarcastic quote for coffee lovers, early risers and tired parents.'),
 ('ResolutionsLoading',['RESOLUTIONS','STILL','LOADING'],'Resolutions Still Loading Funny Sarcastic January Humor','Resolutions still loading - funny sarcastic quote for procrastinators, students and coworkers.'),
 ('PeakedAtBrunch',['I PEAKED','AT','BRUNCH'],'I Peaked At Brunch Funny Sarcastic Weekend Humor','I peaked at brunch - funny sarcastic quote for brunch fans, besties and lazy weekends.')]
DEV=[('VorsaetzeLaden',['VORSÄTZE','WERDEN','GELADEN'],'Vorsätze Werden Geladen Lustiger Spruch Neujahr Humor','Vorsätze werden geladen - lustiger Spruch für Aufschieber, Kollegen und ehrliche Freunde.'),
 ('MotivationImUrlaub',['MEINE MOTIVATION','IST NOCH IM','URLAUB'],'Meine Motivation Ist Noch Im Urlaub Lustiger Spruch','Meine Motivation ist noch im Urlaub - lustiger Spruch für Kollegen, Azubis und Morgenmuffel.')]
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
os.makedirs('/tmp/kt/lean29',exist_ok=True); K.save(keep,'/tmp/kt/lean29/L29.json')
