import json, re, os, numpy as np
from PIL import Image
src=open('/home/claude/pins/mba/tools/gem_1203.py').read(); exec(src[:src.index('D=json.load')])
OUT='/tmp/kt/gem5/out/'; os.makedirs(OUT,exist_ok=True)
M={'mashedpotato':('top_mashedpotato_vintage.jpg','vintage','Mashed Potatoes','bowl of creamy mashed potatoes with melting butter','foodies, home cooks and comfort food lovers','comfort food, potatoes, Thanksgiving dinner','Mashed Potatoes Butter Bowl Vintage Retro Comfort Food','Comfort Food'),
 'gingerale':('top_gingerale_vintage.jpg','vintage','Ginger Ale','glass of fizzy ginger ale with fresh ginger root','soda fans, foodies and fans of bubbly drinks','ginger ale, soda, refreshing drinks','Ginger Ale Glass Fresh Root Vintage Retro Soda Fizzy Drink','Stay Bubbly'),
 'paodequeijo':('top_paodequeijo_doodle.jpg','doodle','Pao de Queijo','three cute cheese bread buns hugging each other','Brazilian food fans, foodies and bakers','Brazilian cheese bread, snacks, baking','Pao De Queijo Cute Cheese Bread Doodle Brazilian Snack','Cheese Bread Squad'),
 'waterrat':('top_waterrat_doodle.jpg','doodle','Water Rats','cute rat in a striped swimsuit with swim cap and goggles','swimmers, swim teams, lifeguards and pool lovers','swimming, swim team, pool days','Cute Swimming Rat Goggles Swim Cap Doodle Swimmer Pool','Swim Squad')}
STY={'vintage':'Retro vintage illustration with halftone texture and warm colors','doodle':'Cute hand drawn doodle illustration with bold outlines and soft colors'}
def uniq(t):
    s=[];o=[]
    for w in t.split():
        if w.lower() not in s: s.append(w.lower()); o.append(w)
    t=' '.join(o)
    while len(t)>60: t=t.rsplit(' ',1)[0]
    return t
D=[]
for k,(fn,sty,word,mot,aud,look,t4,w2) in M.items():
    def mk(lay,shade,title,b1,wd=''):
        b2=STY[sty]+(', on a clean sticker outline' if shade=='D' else '')+'. For women, men, kids and families, birthdays and holidays.'
        pre=(f'I love {word.lower()}. ' if lay==1 else (f'{wd}. ' if lay==2 else ''))
        desc=pre+f'{mot[0].upper()+mot[1:]}. A {sty} illustration for {aud}, with a fun look for {look} and everyday style.'
        ws=re.findall(r'[a-z]+',title.lower()); dup=[w for w in set(ws) if ws.count(w)>1]
        assert len(title)<=60 and len(desc)>=75 and not dup,(title,dup)
        assert not re.search(r'gift|shirt|hoodie|\btee\b',title+b1+b2+desc,re.I)
        D.append(dict(id=f'GEM {k} {sty} L{lay} {shade}',src=fn,layout=lay,word=wd,shade=shade,title=title,b1=b1,b2=b2,desc=desc))
    b1=f'{mot[0].upper()+mot[1:]} in a {sty} style. Fun design for {aud}.'
    mk(1,'H',uniq('I Love '+word+' '+t4),f'I love {word.lower()} with a red heart above a {mot}. Fun design for {aud}.',word)
    mk(4,'H',t4,b1); mk(4,'D',t4,b1)
    mk(2,'H',uniq(w2+' '+t4),f'{w2} - '+b1,w2); mk(2,'D',uniq(w2+' '+t4),f'{w2} - '+b1,w2)
cache={}
for d in D:
    if d['src'] not in cache: cache[d['src']]=cut(d['src'])
    bl,_=block(d['layout'],cache[d['src']],d.get('word',''),d['shade'])
    tee=place(bl,4500,5400,3550); hood=place(bl,4500,4050,4050-590-150)
    tee.save(OUT+d['id']+'.png',optimize=True); hood.save(OUT+d['id']+'_hoodie.png',optimize=True)
    pv=Image.new('RGB',(4500,5400),(212,212,214) if d['shade']=='H' else (58,58,60)); pv.paste(tee,(0,0),tee); pv.resize((1500,1800)).save(OUT+d['id'].replace(' ','_')+'.jpg',quality=85)
    print(d['id'],bl.size,'|',d['title'],flush=True)
# Line Art Earth (nur hell, L1 + L4)
la=open('/home/claude/pins/mba/tools/gem_la_1203.py').read()
exec(la[la.index('LINE='):la.index('M={')]); exec(la[la.index('def block_la'):la.index('for d in new')])
m=thick(cut_la('top_earth_lineart.jpg')); B2='Minimal continuous line drawing in clean black lines. For women, men and families, birthdays and holidays.'
mot='minimal line drawing of planet earth with a small heart'; aud='nature lovers, travelers, teachers and Earth Day fans'
for lay,title,b1,wd,pre in [(4,'Planet Earth Line Art Minimal Drawing Nature Globe World',mot[0].upper()+mot[1:]+f'. Elegant minimal design for {aud}.','',''),
                            (1,'I Love Earth Line Art Minimal Drawing Planet Globe Nature',f'I love earth with a red heart above a {mot}. Elegant design for {aud}.','Earth','I love earth. ')]:
    desc=pre+mot[0].upper()+mot[1:]+f'. A minimal line art design for {aud}, with a clean look for nature, travel and everyday style.'
    d=dict(id=f'GEM earth lineart L{lay} H',src='top_earth_lineart.jpg',layout=lay,word=wd,shade='H',title=title,b1=b1,b2=B2,desc=desc)
    ws=re.findall(r'[a-z]+',title.lower()); assert len(ws)==len(set(ws)) and len(title)<=60
    bl=block_la(lay,m,wd); tee=place(bl,4500,5400,3550); hood=place(bl,4500,4050,4050-590-150)
    tee.save(OUT+d['id']+'.png',optimize=True); hood.save(OUT+d['id']+'_hoodie.png',optimize=True)
    pv=Image.new('RGB',(4500,5400),(212,212,214)); pv.paste(tee,(0,0),tee); pv.resize((1500,1800)).save(OUT+d['id'].replace(' ','_')+'.jpg',quality=85)
    D.append(d); print(d['id'],bl.size,'|',title,flush=True)
json.dump(D,open('/tmp/kt/gem5/designs.json','w'),ensure_ascii=False); print(len(D))
