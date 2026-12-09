# 09.12. (b): gemini_reihenfolge (2) per rembg freigestellt (rembg_1209.py): Pao de Queijo vintage, Water Rats vintage, Earth vintage, Synth vector
# (a) restliche _b: Pao de Queijo, Mashed Potato, Winter-Pinguin, Baby Santa
# alt 08.12.: (a) gemini_korrektur_bei_verkauf: Bird Watching Vintage neu (v2, sicherheitsrand_80 + Sticker-Fix, neue Titel)
#         (b) gemini_reihenfolge (5): Browser-Varianten _b Tiger, Marienkaefer, Kuh (Karneval), Moewe, Robbe, Alligator, Pinguin
import json, re, os, csv
import numpy as np
from PIL import Image
src=open('/home/claude/pins/mba/tools/gem_1203.py').read(); exec(src[:src.index('D=json.load')])
OUT='/tmp/kt/gem9b/out/'; os.makedirs(OUT,exist_ok=True)
API='/home/claude/pins/mba/src/api/'; BR='/home/claude/pins/mba/src/browser/'
_cut=cut
def cutp(path):
    if path.endswith('.png'): return Image.open(path).convert('RGBA')
    global SRC; d,f=os.path.split(path); SRC=d+'/'; return _cut(f)
# key:(file,word,motif,audience,look,title4,L2word,with_L1,style)
CUT='/home/claude/pins/mba/src/cut/'
M={'paodequeijo vintage':(CUT+'top_paodequeijo_vintage.png','Pao De Queijo','woven basket full of golden cheese bread rolls','Brazil food fans, bakers and snack lovers','brunch, coffee breaks, Brazilian cooking','Vintage Basket Of Cheese Bread Retro Brazilian Snack Art','Cheese Bread Club',False,'v'),
 'waterrat vintage':(CUT+'top_waterrat_vintage.png','Water Rats','swim cap and goggles in a big water splash','swimmers, swim team members and pool lovers','swim practice, open water, summer days','Retro Swim Cap And Goggles Splash Vintage Swimmer Art','Pool Life',False,'v'),
 'earth vintage':(CUT+'top_earth_vintage.png','Earth','globe surrounded by colorful retro flowers','nature lovers, gardeners and planet fans','outdoor days, earth day, eco living','Retro Earth Globe With Flowers Vintage Planet Nature Art','Planet Lover',False,'v'),
 'synth vector':(CUT+'top_synth_vector.png','Synth','analog synthesizer keyboard with bold sound waves','synth nerds, music producers and keyboard players','studio sessions, electronic music, live gigs','Analog Synthesizer Keyboard Bold Sound Waves Producer Art','Synth Nerd',False,'x')}
STY={'x':'Bold vector illustration with strong outlines and bright retro colors','d':'Cute hand drawn doodle illustration with bold outlines and soft colors','v':'Retro vintage illustration with halftone texture and warm earthy colors'}
STN={'x':'bold vector','d':'doodle','v':'retro vintage'}
BRAND={'x':None,'d':'Doodle Club Studio','v':None}
def uniq(t):
    s=[];o=[]
    for w in t.split():
        if w.lower() not in s: s.append(w.lower()); o.append(w)
    t=' '.join(o)
    while len(t)>60: t=t.rsplit(' ',1)[0]
    return t
D=[]
for k,(fn,word,mot,aud,look,t4,w2,l1,sty) in M.items():
    def mk(lay,shade,title,b1,wd=''):
        b2=STY[sty]+(', on a clean sticker outline' if shade=='D' else '')+'. For women, men, kids and families, birthdays and holidays.'
        pre=(f'I love {word.lower()}. ' if lay==1 else (f'{wd}. ' if lay==2 else ''))
        desc=pre+f'{mot[0].upper()+mot[1:]}. A {STN[sty]} illustration for {aud}, with a fun look for {look} and everyday style.'
        ws=re.findall(r'[a-z]+',title.lower()); dup=[w for w in set(ws) if ws.count(w)>1]
        assert len(title)<=60 and len(desc)>=75 and not dup,(title,dup)
        assert not re.search(r'gift|geschenk|cadeau|regalo|shirt|hoodie|\btee\b',title+b1+b2+desc,re.I)
        D.append(dict(id=f'GEM {k} L{lay} {shade}',src=fn,layout=lay,word=wd,shade=shade,title=title,b1=b1,b2=b2,desc=desc,sty=sty))
    b1=f'{mot[0].upper()+mot[1:]} in a {STN[sty]} style. Fun design for {aud}.'
    if l1: mk(1,'H',uniq('I Love '+word+' '+t4),f'I love {word.lower()} with a red heart above a {mot}. Fun design for {aud}.',word)
    mk(4,'H',t4,b1); mk(4,'D',t4,b1)
    mk(2,'H',uniq(w2+' '+t4),f'{w2} - '+b1,w2); mk(2,'D',uniq(w2+' '+t4),f'{w2} - '+b1,w2)
def qa80(im,W,H):
    a=np.asarray(im.split()[3]); mx,my=int(W*0.1),int(H*0.1)
    inner=np.zeros_like(a,bool); inner[my:H-my,mx:W-mx]=True
    return not (a[~inner]>0).any()
cache={}; bad=[]
for d in D:
    if d['src'] not in cache: cache[d['src']]=cutp(d['src'])
    bl,_=block(d['layout'],cache[d['src']],d.get('word',''),d['shade'])
    tee=place(bl,4500,5400,min(3550,int(5400*0.9)-590)); hood=place(bl,4500,4050,int(4050*0.9)-590-5)
    if not (qa80(tee,4500,5400) and qa80(hood,4500,4050)): bad.append(d['id']); print('QA80 FAIL',d['id']); continue
    tee.save(OUT+d['id']+'.png',optimize=True); hood.save(OUT+d['id']+'_hoodie.png',optimize=True)
    pv=Image.new('RGB',(4500,5400),(212,212,214) if d['shade']=='H' else (58,58,60)); pv.paste(tee,(0,0),tee); pv.resize((1500,1800)).save(OUT+d['id'].replace(' ','_')+'.jpg',quality=85)
    print(d['id'],bl.size,'|',d['title'],flush=True)
D=[d for d in D if d['id'] not in bad]
json.dump(D,open('/tmp/kt/gem9b/designs.json','w'),ensure_ascii=False)
T=list(csv.reader(open('/home/claude/pins/mba/cut/2026-12-05/2026-12-05_3_Gemini-MashedPotato-GingerAle-PaoDeQueijo-WaterRats-Earth_22D.csv',encoding='utf-8-sig')))
h=T[0]; I={c:i for i,c in enumerate(h)}
tpl={s:[r for r in T[1:] if r[0]==f'GEM gingerale vintage L2 {s}'] for s in 'HD'}
out=[]
for d in D:
    for r in tpl[d['shade']]:
        x=list(r); x[0]=d['id']; x[I['ARTWORK FILE NAME 1']]=d['id']+('_hoodie.png' if r[I['ARTWORK FILE NAME 1']].endswith('_hoodie.png') else '.png')
        x[I['DESIGN TITLE']]=d['title']; x[I['FEATURE BULLET 1']]=d['b1']; x[I['FEATURE BULLET 2']]=d['b2']; x[I['DESCRIPTION']]=d['desc']
        if BRAND[d['sty']]: x[I['BRAND']]=BRAND[d['sty']]
        out.append(x)
with open('/tmp/kt/gem9b/gem.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f,lineterminator='\r\n'); w.writerow(h); w.writerows(out)
print(len(D),'designs',len(out),'products','bad',bad, 'brands',{r[I['BRAND']] for r in out})
