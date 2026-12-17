# 17.12.: gemini_batch_dez Tag 2 - Layout 4 (nur Grafik) fuer 10 Gewinner-Motive + Sprach-/Rollen-Varianten L2; Basis gem_1216 (mba/src/api/w_*.png, Weisshintergrund -> Flood-Fill-Freistellung)
# je Motiv Text-Layout (L2 bzw. L1) hell + dunkel, Texte aus gewinner_2026-12-14; Sprach-Designs nur im eigenen Markt
import json, re, os, csv
import numpy as np
from PIL import Image
src=open('/home/claude/pins/mba/tools/gem_1203.py').read(); exec(src[:src.index('D=json.load')])
OUT='/tmp/kt/gem17/out/'; os.makedirs(OUT,exist_ok=True)
API='/home/claude/pins/mba/src/api/'
_cut=cut
_block=block
def block(layout, mot, word, shade):
    # 16.12.: hohe Motive (Alien, Figuren) begrenzen, damit die Schrift nicht winzig wird
    if layout in (1,2) and mot.height/mot.width>1.15:
        w=int(2600*1.15*mot.width/mot.height); m2=fitw(mot,w)
        pad=Image.new('RGBA',(2600 if layout==2 else 2350, m2.height),(0,0,0,0)); pad.alpha_composite(m2,((pad.width-m2.width)//2,0))
        return _block(layout,pad,word,shade) if shade=='H' else _blockD(layout,m2,word)
    return _block(layout,mot,word,shade)
def _blockD(layout,m2,word):
    st=sticker(m2); pad=Image.new('RGBA',(2600 if layout==2 else 2350, st.height),(0,0,0,0)); pad.alpha_composite(st,((pad.width-st.width)//2,0))
    g=pad; col=CREAM
    if layout==2:
        t=distress(fitw(text_img(word,col),2600 if len(word)>8 else 2000)); return stackv([g,t],140), 2600
    hi=text_img('I',col,820); hh=heart(hi.height*0.95, RED)
    row=Image.new('RGBA',(hi.width+hh.width+60,max(hi.height,hh.height)),(0,0,0,0)); row.alpha_composite(hi,(0,(row.height-hi.height)//2)); row.alpha_composite(hh,(hi.width+60,(row.height-hh.height)//2))
    top=distress(stackv([row,text_img(word,col)],60)); top=fitw(top,min(2600,max(1400,top.width)))
    return stackv([top,g],160), 2600
def cutp(path):
    global SRC; d,f=os.path.split(path); SRC=d+'/'; return _cut(f)
STY={'en':{'x':'Bold vector illustration with strong outlines and bright retro colors','d':'Cute hand drawn doodle illustration with bold outlines and soft colors','v':'Retro vintage illustration with halftone texture and warm earthy colors'},
     'fr':{'d':'Illustration doodle mignonne dessinée à la main avec contours épais','v':'Illustration rétro vintage avec texture tramée et couleurs chaudes'},
     'de':{'v':'Retro Vintage Illustration mit Halbton-Textur und warmen Farben'},
     'it':{'v':'Illustrazione vintage retrò con texture a retino e colori caldi'}}
STK={'en':', on a clean sticker outline','fr':', avec un contour autocollant net','de':', mit sauberem Sticker-Rand','it':', con un contorno adesivo pulito'}
AUD={'en':'. For women, men, kids and families, birthdays and holidays.','fr':'. Pour femme, homme et enfant, carnaval, anniversaire et fêtes.',
     'de':'. Für Damen, Herren und Kinder, Geburtstag, Training und Feiern.','it':'. Per donna, uomo e bambini, compleanni, palestra e feste.'}
STN={'x':'bold vector','d':'doodle','v':'retro vintage'}
MKT={'en':None,'fr':['.fr'],'de':['.de'],'it':['.it']}
# (id, datei, sty, layout, wort, lang, titel, motiv, zielgruppe, look)
STY['it']['d']='Illustrazione doodle carina disegnata a mano con contorni spessi'
STY['de']['d']='Süße handgezeichnete Doodle Illustration mit kräftigen Konturen'
STY['es']={'d':'Ilustración doodle adorable dibujada a mano con contornos gruesos'}
STK['es']=', con un contorno de pegatina limpio'
AUD['es']='. Para mujer, hombre y niños, carnaval, cumpleaños y fiestas.'
MKT['es']=['.es']
S=[
 ('alien doodle','w_alien_doodle','d',4,'Alien Costume','en','Little Green Alien Human Mask Cute Doodle Costume Party',
  'little green alien taking off a human face mask','carnival fans, costume party lovers and sci-fi fans','costume parties, carnival and Mardi Gras'),
 ('gasstation doodle','w_gasstation_doodle','d',4,'Snack Raccoon','en','Snack Raccoon Chips Candy Soda Cute Doodle Junk Food Lover',
  'happy raccoon hugging an armful of chips, candy and soda','snack lovers, road trippers and junk food fans','road trips, truck stops and snack runs'),
 ('gasstation vintage','w_gasstation_vintage','v',4,'Road Trip Snacks','en','Gas Station Snack Pile Chips Jerky Fountain Soda Retro',
  'pile of chips, jerky and a big fountain soda','snack lovers, road trippers and truckers','road trips, travel days and gas station runs'),
 ('middlechild doodle','w_middlechild_doodle','d',4,'Middle Child','en','Three Little Birds Grumpy Middle Sibling Doodle Funny',
  'three little birds on a branch with a grumpy one in the middle','middle kids, siblings and big families','sibling humor, family reunions and holidays'),
 ('reality tv','w_reality_tv_doodle','d',4,'Reality TV','en','Couch Cat Popcorn Retro TV Cute Doodle Binge Watching Fan',
  'happy cat on a couch with popcorn in front of a retro TV','couch potatoes, binge watchers and cat lovers','movie nights, lazy weekends and trash TV'),
 ('rootbeer float','w_rootbeer_float_vintage','v',4,'Root Beer Float','en','Root Beer Float Frosty Mug Ice Cream Vintage Diner Soda',
  'frosty mug of root beer float with vanilla ice cream and a straw','soda fans, diner lovers and dessert fans','classic diners, soda fountains and summer days'),
 ('wrestling doodle','w_wrestling_doodle','d',4,'Wrestling Bear','en','Wrestler Bear Singlet Headgear Cute Doodle Mat Side Sports',
  'cute bear wrestler in a singlet and headgear flexing','wrestlers, wrestling families and coaches','meet days, tournaments and senior night'),
 ('wrestling vintage','w_wrestling_vintage','v',4,'Retro Wrestler','en','Retro Wrestler Flexing Singlet Headgear Vintage Mat Sports',
  'retro wrestler in a singlet and headgear flexing his muscles','wrestlers, wrestling families and coaches','meet days, tournaments and senior night'),
 ('cards vintage','w_cards_vintage','v',4,'Card Night','en','Fanned Playing Cards Hot Coffee Vintage Game Night Retro',
  'fanned playing cards with a hot cup of coffee','card players, game night hosts and grandparents','card games, family game night and cozy evenings'),
 ('gingerale root','w_gingerale_root_doodle','d',4,'Ginger Ale','en','Ginger Root Fizzy Glass Soda Cute Doodle Bubbly Drink Lover',
  'cute ginger root relaxing in a fizzy glass of ginger ale','soda fans, foodies and fans of bubbly drinks','ginger ale, soda and refreshing drinks'),
 ('alien doodle it','w_alien_doodle','d',2,'Costume Da Umano','it','Costume Da Umano Alieno Maschera Divertente Carnevale Doodle',
  'piccolo alieno verde che si toglie la maschera umana','fan del carnevale, delle feste in maschera e della fantascienza','il carnevale, le sfilate e le feste in maschera'),
 ('alien doodle es','w_alien_doodle','d',2,'Disfraz De Humano','es','Disfraz De Humano Alien Máscara Divertido Carnaval Doodle',
  'pequeño alienígena verde que se quita la máscara humana','fans del carnaval, de las fiestas de disfraces y de la ciencia ficción','el carnaval, los desfiles y las fiestas de disfraces'),
 ('alien doodle de','w_alien_doodle','d',2,'Menschenkostüm','de','Menschenkostüm Alien Maske Lustig Karneval Fasching Doodle',
  'kleines grünes Alien nimmt seine Menschenmaske ab','Jecken, Narren, Science-Fiction-Fans und Kostümpartys','Karneval, Fasching, Rosenmontag und Mottopartys'),
 ('wrestling papa','w_wrestling_vintage','v',2,'Wrestling Papa','en','Wrestling Papa Retro Wrestler Flexing Vintage Mat Side Fan',
  'retro wrestler in a singlet and headgear flexing his muscles','proud papas of wrestlers and wrestling families','meet days, tournaments and senior night'),
 ('wrestling nana','w_wrestling_doodle','d',2,'Wrestling Nana','en','Wrestling Nana Cute Bear Headgear Doodle Mat Side Proud Fan',
  'cute bear wrestler in a singlet and headgear flexing','proud nanas of wrestlers and wrestling families','meet days, tournaments and senior night'),
]
def lt(lang,s): return s
B1={'es':'{w} - {M} en estilo {st}. Diseño divertido para {a}.','en':'{w} - {M} in a {st} style. Fun design for {a}.','fr':'{w} - {M} dans un style {st}. Design amusant pour {a}.',
    'de':'{w} - {M} im {st} Stil. Lustiges Design für {a}.','it':'{w} - {M} in stile {st}. Design divertente per {a}.'}
STL={'en':STN,'fr':{'d':'doodle','v':'rétro vintage'},'de':{'v':'Retro Vintage','d':'Doodle'},'it':{'v':'vintage retrò','d':'doodle'},'es':{'d':'doodle'}}
DS={'es':'{w}. {M}. Una ilustración {st} para {a}, con un look divertido para {l} y el día a día.','en':'{w}. {M}. A {st} illustration for {a}, with a fun look for {l} and everyday style.',
    'fr':'{w}. {M}. Une illustration {st} pour {a}, avec un look amusant pour {l} et tous les jours.',
    'de':'{w}. {M}. Eine {st} Illustration für {a}, mit lustigem Look für {l} und den Alltag.',
    'it':'{w}. {M}. Un\'illustrazione {st} per {a}, con un look divertente per {l} e ogni giorno.'}
D=[]
for k,fn,sty,lay,word,lang,title,mot,aud,look in S:
    for shade in 'HD':
        M=mot[0].upper()+mot[1:]; st=STL[lang][sty]
        w_l=('I love '+word.replace('My ','my ').lower() if lang=='en' and lay==1 else word)
        b1=B1[lang].format(w=('I Love '+word if lay==1 else word),M=M,st=st,a=aud)
        b2=STY[lang][sty]+(STK[lang] if shade=='D' else '')+AUD[lang]
        desc=DS[lang].format(w=w_l[0].upper()+w_l[1:],M=M,st=st,a=aud,l=look)
        ws=re.findall(r'\w+',title.lower()); dup=[w for w in set(ws) if ws.count(w)>1]
        assert len(title)<=60 and len(desc)>=75 and len(b1)<=256 and len(b2)<=256 and not dup,(title,dup,len(title))
        assert not re.search(r'gift|geschenk|cadeau|regalo|shirt|hoodie|\btee\b',title+b1+b2+desc,re.I),k
        if lang=='en': assert all(ord(c)<128 for c in title+b1+b2+desc),k
        D.append(dict(id=f'GEM {k} L{lay} {shade}',src=API+fn+'.png',layout=lay,word=word,shade=shade,title=title,b1=b1,b2=b2,desc=desc,sty=sty,lang=lang))
def qa80(im,W,H):
    a=np.asarray(im.split()[3]); mx,my=int(W*0.1),int(H*0.1)
    inner=np.zeros_like(a,bool); inner[my:H-my,mx:W-mx]=True
    return not (a[~inner]>0).any()
import sys
only=sys.argv[1:]
cache={}; bad=[]
for d in D:
    if only and not any(o in d['id'] for o in only): continue
    if d['src'] not in cache: cache[d['src']]=cutp(d['src'])
    bl,_=block(d['layout'],cache[d['src']],d.get('word',''),d['shade'])
    tee=place(bl,4500,5400,min(3550,int(5400*0.9)-590)); hood=place(bl,4500,4050,int(4050*0.9)-590-5)
    if not (qa80(tee,4500,5400) and qa80(hood,4500,4050)): bad.append(d['id']); print('QA80 FAIL',d['id']); continue
    tee.save(OUT+d['id']+'.png',optimize=True); hood.save(OUT+d['id']+'_hoodie.png',optimize=True)
    pv=Image.new('RGB',(4500,5400),(212,212,214) if d['shade']=='H' else (58,58,60)); pv.paste(tee,(0,0),tee); pv.resize((1500,1800)).save(OUT+d['id'].replace(' ','_')+'.jpg',quality=85)
    print(d['id'],bl.size,'|',d['title'],flush=True)
if only: sys.exit()
D=[d for d in D if d['id'] not in bad]
json.dump(D,open('/tmp/kt/gem17/designs.json','w'),ensure_ascii=False)
T=list(csv.reader(open('/home/claude/pins/mba/cut/2026-12-05/2026-12-05_3_Gemini-MashedPotato-GingerAle-PaoDeQueijo-WaterRats-Earth_22D.csv',encoding='utf-8-sig')))
h=T[0]; I={c:i for i,c in enumerate(h)}
tpl={s:[r for r in T[1:] if r[0]==f'GEM gingerale vintage L2 {s}'] for s in 'HD'}
out=[]
for d in D:
    for r in tpl[d['shade']]:
        if MKT[d['lang']] and r[I['MARKETPLACE']] not in MKT[d['lang']]: continue
        x=list(r); x[0]=d['id']; x[I['ARTWORK FILE NAME 1']]=d['id']+('_hoodie.png' if r[I['ARTWORK FILE NAME 1']].endswith('_hoodie.png') else '.png')
        x[I['DESIGN TITLE']]=d['title']; x[I['FEATURE BULLET 1']]=d['b1']; x[I['FEATURE BULLET 2']]=d['b2']; x[I['DESCRIPTION']]=d['desc']
        x[I['BRAND']]='Doodle Club Studio'
        out.append(x)
with open('/tmp/kt/gem17/gem.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f,lineterminator='\r\n'); w.writerow(h); w.writerows(out)
print(len(D),'designs',len(out),'products','bad',bad)
