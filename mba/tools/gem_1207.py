# Gemini Browser-Varianten (_b), gemini_reihenfolge (5) / gemini_stiltest; sicherheitsrand_80 mit Pflicht-QA
import json, re, os, csv
import numpy as np
from PIL import Image
src=open('/home/claude/pins/mba/tools/gem_1203.py').read(); exec(src[:src.index('D=json.load')])
SRC='/home/claude/pins/mba/src/browser/'
OUT='/tmp/kt/gem7/out/'; os.makedirs(OUT,exist_ok=True)
# key:(file,word,motif,audience,look,title4,L2word,with_L1)
M={'biceps':('b_xah3c3.jpg','Biceps','cute sloth flexing his biceps with a little dumbbell','gym girls, lifters and fitness fans','arm day, lifting, gym humor','Cute Sloth Flexing Biceps Doodle Funny Gym Workout','Slow Gains',True),
 'schlager':('b_cf55gt.jpg','Schlager','happy dachshund dancing under a sparkling disco ball','party people, dog lovers and dance fans','dance nights, retro disco, happy dogs','Dancing Dachshund Disco Ball Doodle Party Dog Retro','Party Mode',False),
 'spaghetti':('b_86ol5w.jpg','Spaghetti','happy orange cat holding a fork full of spaghetti','pasta lovers, cat owners and foodies','Italian food, pasta nights, cute cats','Cute Cat Eating Spaghetti Doodle Pasta Lover Kitty','Pasta Please',False),
 'running':('b_m1hjnp.jpg','Running','cute turtle jogging in sneakers and a headband','runners, joggers and run club friends','slow running, race days, fun runs','Cute Turtle Jogging Doodle Funny Slow Runner Club','Slow Runner',False),
 'birdwatching':('b_58tmcv.jpg','Bird Watching','cute owl with binoculars around its neck','birders, hikers and nature lovers','bird watching, forest walks, wildlife','Cute Owl Binoculars Doodle Birder Nature Bird Lover','Birding Era',False),
 'waterrat':('b_5mkevb.jpg','Swimming','cute rat with swim cap and goggles ready for the pool','swimmers, swim team friends and pool lovers','swim practice, pool days, open water','Cute Rat Swim Cap Goggles Doodle Swimmer Pool Animal','Swim Squad',False)}
STYB='Cute hand drawn doodle illustration with bold outlines and soft colors'
def uniq(t):
    s=[];o=[]
    for w in t.split():
        if w.lower() not in s: s.append(w.lower()); o.append(w)
    t=' '.join(o)
    while len(t)>60: t=t.rsplit(' ',1)[0]
    return t
D=[]
for k,(fn,word,mot,aud,look,t4,w2,l1) in M.items():
    def mk(lay,shade,title,b1,wd=''):
        b2=STYB+(', on a clean sticker outline' if shade=='D' else '')+'. For women, men, kids and families, birthdays and holidays.'
        pre=(f'I love {word.lower()}. ' if lay==1 else (f'{wd}. ' if lay==2 else ''))
        desc=pre+f'{mot[0].upper()+mot[1:]}. A doodle illustration for {aud}, with a fun look for {look} and everyday style.'
        ws=re.findall(r'[a-z]+',title.lower()); dup=[w for w in set(ws) if ws.count(w)>1]
        assert len(title)<=60 and len(desc)>=75 and not dup,(title,dup)
        assert not re.search(r'gift|geschenk|cadeau|regalo|shirt|hoodie|\btee\b',title+b1+b2+desc,re.I)
        D.append(dict(id=f'GEM {k} doodle_b L{lay} {shade}',src=fn,layout=lay,word=wd,shade=shade,title=title,b1=b1,b2=b2,desc=desc))
    b1=f'{mot[0].upper()+mot[1:]} in a doodle style. Fun design for {aud}.'
    if l1: mk(1,'H',uniq('I Love '+word+' '+t4),f'I love {word.lower()} with a red heart above a {mot}. Fun design for {aud}.',word)
    mk(4,'H',t4,b1); mk(4,'D',t4,b1)
    mk(2,'H',uniq(w2+' '+t4),f'{w2} - '+b1,w2); mk(2,'D',uniq(w2+' '+t4),f'{w2} - '+b1,w2)
def qa80(im,W,H):
    a=np.asarray(im.split()[3]); mx,my=int(W*0.1),int(H*0.1)
    inner=np.zeros_like(a,bool); inner[my:H-my,mx:W-mx]=True
    return not (a[~inner]>0).any()
cache={}; bad=[]
for d in D:
    if d['src'] not in cache: cache[d['src']]=cut(d['src'])
    bl,_=block(d['layout'],cache[d['src']],d.get('word',''),d['shade'])
    tee=place(bl,4500,5400,min(3550,int(5400*0.9)-590)); hood=place(bl,4500,4050,int(4050*0.9)-590-5)
    if not (qa80(tee,4500,5400) and qa80(hood,4500,4050)): bad.append(d['id']); print('QA80 FAIL',d['id']); continue
    tee.save(OUT+d['id']+'.png',optimize=True); hood.save(OUT+d['id']+'_hoodie.png',optimize=True)
    pv=Image.new('RGB',(4500,5400),(212,212,214) if d['shade']=='H' else (58,58,60)); pv.paste(tee,(0,0),tee); pv.resize((1500,1800)).save(OUT+d['id'].replace(' ','_')+'.jpg',quality=85)
    print(d['id'],bl.size,'|',d['title'],flush=True)
D=[d for d in D if d['id'] not in bad]
json.dump(D,open('/tmp/kt/gem7/designs.json','w'),ensure_ascii=False)
T=list(csv.reader(open('/home/claude/pins/mba/cut/2026-12-05/2026-12-05_3_Gemini-MashedPotato-GingerAle-PaoDeQueijo-WaterRats-Earth_22D.csv',encoding='utf-8-sig')))
h=T[0]; I={c:i for i,c in enumerate(h)}
tpl={s:[r for r in T[1:] if r[0]==f'GEM gingerale vintage L2 {s}'] for s in 'HD'}
out=[]
for d in D:
    for r in tpl[d['shade']]:
        x=list(r); x[0]=d['id']; x[I['ARTWORK FILE NAME 1']]=d['id']+('_hoodie.png' if r[I['ARTWORK FILE NAME 1']].endswith('_hoodie.png') else '.png')
        x[I['DESIGN TITLE']]=d['title']; x[I['FEATURE BULLET 1']]=d['b1']; x[I['FEATURE BULLET 2']]=d['b2']; x[I['DESCRIPTION']]=d['desc']; out.append(x)
with open('/tmp/kt/gem7/gem.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f,lineterminator='\r\n'); w.writerow(h); w.writerows(out)
print(len(D),'designs',len(out),'products','bad',bad)
