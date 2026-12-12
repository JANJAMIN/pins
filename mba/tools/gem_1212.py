# 12.12.: letztes ungenutztes API-Motiv top_gingerale_lineart (Line Art nur hell, Luminanz->Alpha laut gemini_lineart_fix), L1 + L2 'Stay Bubbly' + L4
import json, re, os, csv, numpy as np
from PIL import Image
src=open('/home/claude/pins/mba/tools/gem_la_1203.py').read(); exec(src[:src.index('M={')])
src2=open('/home/claude/pins/mba/tools/gem_la_1203.py').read(); exec(src2[src2.index('def block_la'):src2.index('for d in new:')])
OUT='/tmp/kt/gem12/out/'; os.makedirs(OUT,exist_ok=True)
k='gingerale'; fn='top_gingerale_lineart.jpg'; word='Ginger Ale'
mot='minimal one line drawing of a fizzy glass of ginger ale with ice cubes and fresh ginger root'
aud='ginger ale fans, soda lovers and minimalists'; look='ginger ale, fizzy drinks, minimal art'
B2='Minimal continuous line drawing in clean black lines. For women, men and families, birthdays and holidays.'
b1=mot[0].upper()+mot[1:]+f'. Elegant minimal design for {aud}.'
D=[]
def add(lay,title,b,wd,pre):
    desc=pre+mot[0].upper()+mot[1:]+f'. A minimal line art design for {aud}, with a clean look for {look} and everyday style.'
    ws=re.findall(r'[a-z]+',title.lower()); assert len(ws)==len(set(ws)) and len(title)<=60 and len(desc)>=75,title
    assert not re.search(r'gift|geschenk|cadeau|regalo|shirt|hoodie|\btee\b',title+b+B2+desc,re.I)
    D.append(dict(id=f'GEM {k} lineart L{lay} H',src=fn,layout=lay,word=wd,shade='H',title=title,b1=b,b2=B2,desc=desc))
add(4,'Ginger Ale Glass Line Art Minimal Continuous Drawing Soda',b1,'','')
add(1,'I Love Ginger Ale Line Art Minimal Drawing Fizzy Soda',f'I love ginger ale with a red heart above a {mot}. Elegant design for {aud}.',word,'I love ginger ale. ')
add(2,'Stay Bubbly Ginger Ale Line Art Minimal Drawing Soda Fan','Stay Bubbly - '+b1,'Stay Bubbly','Stay bubbly. ')
def qa80(im,W,H):
    a=np.asarray(im.split()[3]); mx,my=int(W*0.1),int(H*0.1); inner=np.zeros_like(a,bool); inner[my:H-my,mx:W-mx]=True
    return not (a[~inner]>0).any()
m=thick(cut_la(fn)); bad=[]
for d in D:
    bl=block_la(d['layout'],m,d['word'])
    tee=place(bl,4500,5400,3550); hood=place(bl,4500,4050,int(4050*0.9)-590-5)
    if not (qa80(tee,4500,5400) and qa80(hood,4500,4050)): bad.append(d['id']); print('QA80 FAIL',d['id']); continue
    tee.save(OUT+d['id']+'.png',optimize=True); hood.save(OUT+d['id']+'_hoodie.png',optimize=True)
    pv=Image.new('RGB',(4500,5400),(212,212,214)); pv.paste(tee,(0,0),tee); pv.resize((1500,1800)).save(OUT+d['id'].replace(' ','_')+'.jpg',quality=85)
    print(d['id'],bl.size,d['title'])
D=[d for d in D if d['id'] not in bad]; json.dump(D,open('/tmp/kt/gem12/designs.json','w'))
T=list(csv.reader(open('/home/claude/pins/mba/cut/2026-12-05/2026-12-05_3_Gemini-MashedPotato-GingerAle-PaoDeQueijo-WaterRats-Earth_22D.csv',encoding='utf-8-sig')))
h=T[0]; I={c:i for i,c in enumerate(h)}; tpl=[r for r in T[1:] if r[0]=='GEM gingerale vintage L2 H']
out=[]
for d in D:
    for r in tpl:
        x=list(r); x[0]=d['id']; x[I['ARTWORK FILE NAME 1']]=d['id']+('_hoodie.png' if r[I['ARTWORK FILE NAME 1']].endswith('_hoodie.png') else '.png')
        x[I['DESIGN TITLE']]=d['title']; x[I['FEATURE BULLET 1']]=d['b1']; x[I['FEATURE BULLET 2']]=d['b2']; x[I['DESCRIPTION']]=d['desc']; out.append(x)
with open('/tmp/kt/gem12/gem.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f,lineterminator='\r\n'); w.writerow(h); w.writerows(out)
print(len(D),'designs',len(out),'products','bad',bad,'brands',{r[I['BRAND']] for r in out})
