import json, re, os, numpy as np
from PIL import Image
src=open('/home/claude/pins/mba/tools/gem_1203.py').read(); exec(src[:src.index('D=json.load')])
CUT='/home/claude/pins/mba/src/cut/'
def load(fn):
    im=Image.open(CUT+fn).convert('RGBA'); return im.crop(im.getbbox())
M={'schlager':('top_schlager_vintage.png','Schlager','sparkling retro disco ball with gold and blue mirror tiles and stars','Schlager fans, party people, dancers and music lovers','Schlager party, disco, dancing','Disco Ball Vintage Retro Schlager Party Music Dancing','Party Mode'),
 'spaghetti':('top_spaghetti_vintage.png','Spaghetti','fork twirling a big bite of spaghetti with tomato sauce','pasta lovers, foodies, home cooks and Italian food fans','pasta, spaghetti, Italian food','Spaghetti Fork Vintage Retro Pasta Foodie Italian Food','Pasta Lover'),
 'alligator':('top_alligator_vintage.png','Alligators','cool alligator with sunglasses and a yellow bandana','alligator fans, reptile lovers, Florida fans and kids','alligators, reptiles, swamp life','Cool Alligator Sunglasses Vintage Retro Reptile Gator','Swamp Vibes')}
D=[]
for k,(fn,word,mot,aud,look,t4,w2) in M.items():
    def mk(lay,shade,title,b1,wd=''):
        b2='Retro vintage illustration with halftone texture and warm colors'+(', on a clean sticker outline' if shade=='D' else '')+'. For women, men, kids and families, birthdays and holidays.'
        pre=(f'I love {word.lower()}. ' if lay==1 else (f'{wd}. ' if lay==2 else ''))
        desc=pre+f'{mot[0].upper()+mot[1:]}. A retro vintage illustration for {aud}, with a classic look for {look} and everyday style.'
        ws=re.findall(r'[a-z]+',title.lower()); dup=[w for w in set(ws) if ws.count(w)>1]
        assert len(title)<=60 and len(desc)>=75 and not dup,(title,len(title),dup)
        assert not re.search(r'gift|shirt|hoodie|\btee\b',title+b1+b2+desc,re.I)
        D.append(dict(id=f'GEM {k} vintage L{lay} {shade}',src=fn,layout=lay,word=wd,shade=shade,title=title,b1=b1,b2=b2,desc=desc))
    b1=f'{mot[0].upper()+mot[1:]} in a retro vintage style. Cool design for {aud}.'
    l1=' '.join(w for w in ('I Love '+word+' '+t4).split() if True)
    ws=[];l1t=[]
    for w in l1.split():
        if w.lower() in ws: continue
        ws.append(w.lower()); l1t.append(w)
    l1=' '.join(l1t)
    while len(l1)>60: l1=l1.rsplit(' ',1)[0]
    mk(1,'H',l1,f'I love {word.lower()} with a red heart above a {mot}. Cool design for {aud}.',word)
    mk(4,'H',t4,b1); mk(4,'D',t4,b1)
    t2=' '.join(dict.fromkeys(w for w in (w2+' '+t4).split()).keys()) if False else w2+' '+t4
    _s=[];_o=[]
    for w in t2.split():
        if w.lower() not in _s: _s.append(w.lower()); _o.append(w)
    t2=' '.join(_o)
    while len(t2)>60: t2=t2.rsplit(' ',1)[0]
    mk(2,'H',t2,f'{w2} - '+b1,w2); mk(2,'D',t2,f'{w2} - '+b1,w2)
os.makedirs(OUT,exist_ok=True); cache={}
for d in D:
    if d['src'] not in cache: cache[d['src']]=load(d['src'])
    bl,_=block(d['layout'],cache[d['src']],d.get('word',''),d['shade'])
    tee=place(bl,4500,5400,3550); hood=place(bl,4500,4050,4050-590-150)
    tee.save(OUT+d['id']+'.png',optimize=True); hood.save(OUT+d['id']+'_hoodie.png',optimize=True)
    pv=Image.new('RGB',(4500,5400),(212,212,214) if d['shade']=='H' else (58,58,60)); pv.paste(tee,(0,0),tee); pv.resize((1500,1800)).save(OUT+d['id'].replace(' ','_')+'.jpg',quality=85)
    print(d['id'],bl.size,'|',d['title'])
json.dump(D,open('/tmp/kt/gem/designs.json','w'),ensure_ascii=False)
