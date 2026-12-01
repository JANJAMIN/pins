import numpy as np, json, csv, io, re
from PIL import Image
from scipy import ndimage
im=Image.open('/home/claude/pins/mba/src/api/xmas_pinguin_doodle.jpg').convert('RGB'); a=np.asarray(im).astype(int)
lum=a.mean(2); light=lum>232
lab,n=ndimage.label(light); border=set(np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]))-{0}
bg=np.isin(lab,list(border))
alpha=np.where(bg,0,255).astype(np.uint8)
# weiche Kante
alpha=ndimage.grey_closing(alpha,size=3)
ys,xs=np.where(alpha>0); 
# Komponenten: nur grosse behalten (Hals-Linien raus)
lab2,n2=ndimage.label(alpha>0); sizes=ndimage.sum(alpha>0,lab2,range(1,n2+1)); keep=np.isin(lab2,1+np.where(sizes>5000)[0])
alpha=np.where(keep,alpha,0).astype(np.uint8)
ys,xs=np.where(alpha>0); y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max()
rgba=np.dstack([np.asarray(im),alpha])[y0:y1+1,x0:x1+1]
mot=Image.fromarray(rgba,'RGBA'); print('motif',mot.size,(x0,y0,x1,y1))
def place(W,H,tw,top,maxh):
    s=min(tw/mot.width, maxh/mot.height); m=mot.resize((round(mot.width*s),round(mot.height*s)),Image.LANCZOS)
    c=Image.new('RGBA',(W,H),(0,0,0,0)); c.alpha_composite(m,((W-m.width)//2,top)); return c,m.size
ID='GEM xmaspinguin L4 H'
tee,s1=place(4500,5400,2950,590,3550); hood,s2=place(4500,4050,2950,590,4050-590-150)
print(s1,s2)
tee.save(f'/home/claude/pins/mba/cut/{ID}.png',optimize=True); hood.save(f'/home/claude/pins/mba/cut/{ID}_hoodie.png',optimize=True)
B=json.load(open('/tmp/kt/kit/browser_cfg.json'))
APP=['Standard t-shirt','Premium t-shirt','Comfort colors heavyweight t-shirt','V-neck t-shirt','Crop top','Comfort colors crop sweatshirt','Tank top','Long sleeve t-shirt','Raglan','Sweatshirt','Pullover hoodie','Zip hoodie']
title='Cute Christmas Penguin Winter Hat Scarf Doodle Holiday'
b1='Cute doodle penguin in a cozy knit hat with pom pom and a striped scarf. Sweet winter and Christmas design for penguin lovers.'
b2='Hand drawn cartoon style with bold outlines and warm festive colors. For women, men, kids, families and holiday parties.'
ds='Cute Christmas penguin doodle with an orange knit hat, red and teal striped scarf and happy face. A cozy winter illustration for penguin fans, family Christmas photos, holiday parties and snowy days.'
for t in (title,b1,b2,ds): assert not re.search(r'gift|shirt|hoodie|\btee\b',t,re.I)
ws=re.findall('[a-z]+',title.lower()); assert len(ws)==len(set(ws)) and len(title)<=60 and len(ds)>=75
head=['DESIGN ID','MARKETPLACE','PRODUCT TYPE','ARTWORK LOCATION 1','ARTWORK FILE NAME 1','ARTWORK LOCATION 2','ARTWORK FILE NAME 2','FIT TYPE 1','FIT TYPE 2','FIT TYPE 3','FIT TYPE 4']+[f'COLOR {i}' for i in range(1,11)]+['LIST PRICE','BRAND','DESIGN TITLE','FEATURE BULLET 1','FEATURE BULLET 2','DESCRIPTION','SEARCHABILITY']
q=lambda v: '"'+str(v).replace('"','""')+'"' if re.search(r'[",\n]',str(v)) else str(v)
out=[','.join(map(q,head))]
for p in B['products']:
    if p['product'] not in APP: continue
    cols=p.get('colors_light') or []
    if not cols: continue
    fn=ID+('_hoodie' if p['art']=='hoodie' else '')+'.png'
    for mk in p['markets']:
        fits=(p.get('fits') or [])+['']*4; cl=cols[:10]+['']*10
        out.append(','.join(map(q,[ID,mk,p['product'],'Front',fn,'','',*fits[:4],*cl[:10],p['price'].get(mk,p['price']['default']),'Doodle Club Studio',title,b1,b2,ds,'Searchable'])))
csvt='﻿'+'\r\n'.join(out)+'\r\n'; open('/home/claude/pins/mba/cut/gem_test_2026-12-01.csv','w',newline='').write(csvt)
print('products',len(out)-1)
prev=Image.new('RGB',(4500,5400),(212,212,214)); prev.paste(tee,(0,0),tee); prev.resize((1500,1800)).save('/home/claude/pins/archive/2026-12-01/GEM_xmaspinguin_L4_H.jpg',quality=85)
