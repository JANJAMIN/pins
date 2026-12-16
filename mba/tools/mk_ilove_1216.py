# 16.12.: I Love - Gewinner-Ausbau (gewinner_2026-12-14 Punkte 7 Fitness IT/DE, 8 Kartenspiele, 9 K-Pop, 10 Earth DE, 11 UK-Handwerk) + Fangnetz EN
import json, re, sys, os, copy
sys.path.insert(0,'/home/claude/pins/mba/tools')
src=open('/home/claude/pins/mba/tools/mk_ilove_1215.py').read()
exec(src[:src.index('# (1) I LOVE MY KIND')].replace("OUT='/home/claude/pins/mba/run/2026-12-15/'","OUT='/home/claude/pins/mba/run/2026-12-16/'"))
def lang_cfg(c,tld,lg,tpl,pad):
    c=copy.deepcopy(c); c['markets']={tld:lg}; c['title_tpl']={lg:'{a}'}
    for p in c['products']: p['markets']=[tld]; p['price']={'default':p['price']['default']}
    c['text_tpl']={lg+'|default':tpl}; c['desc_pad']=pad; return c
IT=['Design retrò {a} con scritta vintage in grassetto e cuore rosso. Idea divertente per donna, uomo e chi ama {w}.',
    'Tipografia iconica in classico stile I Love. Perfetto per {k}, compleanni, feste e ogni giorno con il sorriso.',
    '{a} - design retrò I Love iconico con cuore rosso e scritta vintage in grassetto. Per tutti quelli che amano {w}.']
FR=['Design rétro {a} avec typographie vintage épaisse et cœur rouge. Idée amusante pour femme, homme et fans de {w}.',
    'Typographie iconique dans le style I Love classique. Parfait pour {k}, anniversaires, fêtes et tous les jours.',
    '{a} - design rétro I Love iconique avec cœur rouge et typographie vintage épaisse. Pour tous ceux qui aiment {w}.']
ES=['Diseño retro {a} con letras vintage gruesas y corazón rojo. Idea divertida para mujer, hombre y fans de {w}.',
    'Tipografía icónica en el clásico estilo I Love. Perfecto para {k}, cumpleaños, fiestas y todos los días.',
    '{a} - diseño retro I Love icónico con corazón rojo y letras vintage gruesas. Para todos los que aman {w}.']
itc=lambda c: lang_cfg(c,'.it','it',IT,'Design retrò I Love con cuore rosso.')
frc=lambda c: lang_cfg(c,'.fr','fr',FR,'Design rétro I Love avec cœur rouge.')
esc=lambda c: lang_cfg(c,'.es','es',ES,'Diseño retro I Love con corazón rojo.')
# EN Fangnetz (.com+.co.uk, hell)
EN={'Tradesman, British Builder, Hard Worker':'Plastering,Bricklaying,Joinery,Stonemasonry,Scaffolding,Concrete Work,Glazing',
 'Countryside, Old Craft, Tradition':'Tree Surgery,Chimney Sweeping,Farriery,Thatching,Dry Stone Walling,Sign Painting',
 'Korean Culture, Binge Watching, Fan Girl':'K-Drama','Japanese Music, Fan Girl, Concert':'J-Pop','Korean Food, Foodie, Lunch Box':'Gimbap',
 'Card Night, Game Lover, Family Games':'Spades,Rummy,Pinochle,Solitaire',
 'Funny Retro, Nostalgia, Weekend Fun':'Swap Meets,Drive-In Movies','Funny Retro, Soda Lover, Classic Drinks':'Cherry Soda,Soda Fountains',
 'First Responder, Hero, Proud Crew':'Firefighting,Dispatching','Medical Team, Clinic Life, Healthcare':'Veterinary Medicine,Dental Hygiene,Pediatrics',
 'Office Life, Coworker, Numbers':'Payroll,Auditing,Actuarial Science','Tech Life, Computer Nerd, Coworker':'Cybersecurity,IT Support,Help Desk',
 'Book Nerd, Library Life, Reader':'Librarianship','Hard Worker, Service Crew, Bug Hunter':'Pest Control','Beauty Pro, Skin Care, Spa Life':'Esthetics',
 'Craft Spirits, Maker, Old School':'Distilling','Ocean Life, Diving, Fisherman':'Spearfishing'}
enH=[('Explore','I Love '+w,k) for k,s in EN.items() for w in s.split(',')]+[('default','I Love My Stepkids','Blended Family, Stepmom Stepdad, Family Humor'),('default','I Love My Godchildren','Godparent, Godmother Godfather, Family')]
enH=[(('Food' if w in ('I Love Gimbap',) else 'Drinks' if 'Soda' in w or 'Birch' in w else cl),w,k) for cl,w,k in enH]
DK=['K-Drama','J-Pop','Drive-In Movies','Swap Meets','Firefighting','Cybersecurity','Spades']
enD=[(cl,w,'Vintage Style, '+k) for cl,w,k in enH if w[7:] in DK]
# DE (.de): Fitness (Bizeps-Titelstil), Earth, K-Pop
DEF=[('Triceps','Trizeps, Fitnessstudio, Krafttraining'),('Leg Day','Beintag, Fitnessstudio, Krafttraining'),('Deadlifts','Kreuzheben, Fitnessstudio, Kraftsport'),
     ('Squats','Kniebeugen, Fitnessstudio, Beintraining'),('Planet Earth','Erde, Umwelt, Natur, Klimaschutz'),('Mother Earth','Mutter Erde, Natur, Umwelt, Garten'),('K-Pop','Koreanische Musik, Fan, Konzert, Tanz')]
deH=[('default','I Love '+w,k) for w,k in DEF]; deD=[('default','I Love '+w,'Retro Stil, '+k) for w,k in DEF if w in ('Triceps','Deadlifts','Planet Earth','K-Pop')]
ITF=[('Triceps','Tricipiti, Palestra, Bodybuilding'),('Leg Day','Allenamento Gambe, Palestra, Fitness'),('Deadlifts','Stacco Da Terra, Palestra, Powerlifting'),
     ('Squats','Accosciata, Palestra, Allenamento Gambe'),('K-Pop','Musica Coreana, Fan, Concerto, Ballo')]
itH=[('default','I Love '+w,k) for w,k in ITF]; itD=[('default','I Love '+w,'Stile Retrò, '+k) for w,k in ITF if w in ('Triceps','Deadlifts','Squats')]
FRF=[('K-Drama','Séries Coréennes, Fan, Soirée Télé'),('J-Pop','Musique Japonaise, Fan, Concert'),('Kimchi','Cuisine Coréenne, Gourmand, Épicé'),
     ('Tteokbokki','Cuisine Coréenne, Gourmand, Street Food'),('Coinche','Jeu De Cartes, Belote, Soirée Entre Amis'),('Tarot','Jeu De Cartes, Soirée Entre Amis, Famille')]
frH=[('default','I Love '+w,k) for w,k in FRF]; frD=[('default','I Love '+w,'Style Rétro, '+k) for w,k in FRF]
ESF=[('K-Pop','Música Coreana, Fan, Concierto, Baile'),('Chinchón','Juego De Cartas, Partida, Amigos')]
esH=[('default','I Love '+w,k) for w,k in ESF]; esD=[('default','I Love '+w,'Estilo Retro, '+k) for w,k in ESF]
SETS={'ilA':(base,build(enH)),'ilAD':(dark(base),build(enD,new=False,tag='D')),
      'ilDE':(de(base),build(deH,new=False,tag='DE')),'ilDED':(dark(de(base)),build(deD,new=False,tag='DED')),
      'ilIT':(itc(base),build(itH,new=False,tag='IT')),'ilITD':(dark(itc(base)),build(itD,new=False,tag='ITD')),
      'ilFR':(frc(base),build(frH,new=False,tag='FR')),'ilFRD':(dark(frc(base)),build(frD,new=False,tag='FRD')),
      'ilES':(esc(base),build(esH,new=False,tag='ES')),'ilESD':(dark(esc(base)),build(esD,new=False,tag='ESD'))}
os.makedirs('/tmp/kt/il',exist_ok=True)
for n,(cfg,rows) in SETS.items():
    lang=n not in ('ilA','ilAD')
    open(OUT+n+'.tsv','w').write('\n'.join('\t'.join([r['cluster'],r['shirt_text'],r['kw']]+(['',r['kw']] if lang else ['',''])+['']*6+['']) for r in rows)+'\n')
    json.dump(cfg,open(OUT+n+'_cfg.json','w')); json.dump(rows,open(f'/tmp/kt/il/{n}16_rows.json','w'))
    print(n,len(rows),[r['title'] for r in rows][:3])
