import json, re
B=json.load(open('/tmp/kt/kit/browser_cfg.json')); D=json.load(open('/tmp/kt/gem5/designs.json'))
APP=['Standard t-shirt','Premium t-shirt','Comfort colors heavyweight t-shirt','V-neck t-shirt','Crop top','Comfort colors crop sweatshirt','Tank top','Long sleeve t-shirt','Raglan','Sweatshirt','Pullover hoodie','Zip hoodie']
head=['DESIGN ID','MARKETPLACE','PRODUCT TYPE','ARTWORK LOCATION 1','ARTWORK FILE NAME 1','ARTWORK LOCATION 2','ARTWORK FILE NAME 2','FIT TYPE 1','FIT TYPE 2','FIT TYPE 3','FIT TYPE 4']+[f'COLOR {i}' for i in range(1,11)]+['LIST PRICE','BRAND','DESIGN TITLE','FEATURE BULLET 1','FEATURE BULLET 2','DESCRIPTION','SEARCHABILITY']
q=lambda v: '"'+str(v).replace('"','""')+'"' if re.search(r'[",\n]',str(v)) else str(v)
out=[','.join(map(q,head))]; per={}
for d in D:
    ID=d['id']; n=0
    for p in B['products']:
        if p['product'] not in APP: continue
        cols=p.get('colors_light' if d['shade']=='H' else 'colors_dark') or []
        if not cols: continue
        fn=ID+('_hoodie' if p['art']=='hoodie' else '')+'.png'
        for mk in p['markets']:
            fits=(p.get('fits') or [])+['']*4; cl=cols[:10]+['']*10
            out.append(','.join(map(q,[ID,mk,p['product'],'Front',fn,'','',*fits[:4],*cl[:10],p['price'].get(mk,p['price']['default']),'Doodle Club Studio',d['title'],d['b1'],d['b2'],d['desc'],'Searchable']))); n+=1
    per[ID]=n
csvt='﻿'+'\r\n'.join(out)+'\r\n'
name='2026-12-05_3_Gemini-MashedPotato-GingerAle-PaoDeQueijo-WaterRats-Earth_%dD'%len(D)
open('/tmp/kt/gem5/'+name+'.csv','w',newline='',encoding='utf-8').write(csvt)
print(name,'products',len(out)-1,per)
