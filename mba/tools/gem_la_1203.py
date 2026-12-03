import json, re, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
src=open('/home/claude/pins/mba/tools/gem_1203.py').read(); exec(src[:src.index('D=json.load')])
LINE=(0x11,0x11,0x11)
def cut_la(fn):
    a=np.asarray(Image.open(SRC+fn).convert('L')).astype(float)
    al=np.clip((200-a)/(200-110),0,1)
    lab,n=ndimage.label(al>0.15); sizes=ndimage.sum(al>0.15,lab,range(1,n+1))
    al=np.where(np.isin(lab,1+np.where(sizes>60)[0]),al,0)
    ys,xs=np.where(al>0.15); y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max()
    A=Image.fromarray((al*255).astype(np.uint8)).crop((x0-4,y0-4,x1+5,y1+5))
    im=Image.new('RGBA',A.size,LINE+(255,)); im.putalpha(A); return im
def thick(m,px=3):
    al=m.split()[3].filter(ImageFilter.MaxFilter(px)); o=Image.new('RGBA',m.size,LINE+(255,)); o.putalpha(al); return o
M={'penguin':('top_penguin_lineart.jpg','Penguins','minimal one line drawing of a standing penguin','penguin lovers, zoo fans and minimalists','penguins, animals, minimal art','Chill','Penguin Line Art Minimal Continuous Drawing Animal Lover'),
 'biceps':('top_biceps_lineart.jpg','Biceps','minimal one line drawing of a flexed arm with strong biceps','gym girls, lifters and fitness fans','gym, workout, strong arms','','Biceps Line Art Minimal Continuous Drawing Gym Fitness'),
 'spritz':('top_spritz_lineart.jpg','Spritz','minimal one line drawing of a spritz cocktail glass with orange slice','spritz fans, cocktail lovers and summer people','spritz, cocktails, aperitivo','Spritz Time','Spritz Cocktail Line Art Minimal Continuous Drawing Summer'),
 'running':('top_running_lineart.jpg','Running','minimal one line drawing of a woman running','runners, joggers, marathon and run club members','running, jogging, marathon','Run Club','Running Woman Line Art Minimal Continuous Drawing Runner'),
 'spaghetti':('top_spaghetti_lineart.jpg','Spaghetti','minimal one line drawing of a bowl of spaghetti with forks','pasta lovers, foodies and Italian food fans','pasta, spaghetti, Italian food','','Spaghetti Bowl Line Art Minimal Continuous Drawing Pasta'),
 'alligator':('top_alligator_lineart.jpg','Alligators','minimal one line drawing of an alligator','alligator fans, reptile lovers and Florida fans','alligators, reptiles, minimal art','','Alligator Line Art Minimal Continuous Drawing Reptile'),
 'birdwatching':('top_birdwatching_lineart.jpg','Bird Watching','minimal one line drawing of a robin on a branch','bird watchers, birders, nature lovers and hikers','bird watching, birder, robin','','Robin Bird Line Art Minimal Continuous Drawing Birder')}
L1T={'penguin':'I Love Penguins Line Art Minimal Continuous Drawing','biceps':'I Love Biceps Line Art Minimal Continuous Drawing Gym','spritz':'I Love Spritz Cocktail Line Art Minimal Drawing Summer',
 'running':'I Love Running Line Art Minimal Continuous Drawing Runner','spaghetti':'I Love Spaghetti Line Art Minimal Drawing Pasta Foodie',
 'alligator':'I Love Alligators Line Art Minimal Continuous Drawing','birdwatching':'I Love Bird Watching Robin Line Art Minimal Drawing'}
L2T={'penguin':'Chill Penguin Line Art Minimal Continuous Drawing Animal','spritz':'Spritz Time Cocktail Line Art Minimal Drawing Summer','running':'Run Club Woman Line Art Minimal Continuous Drawing Runner'}
D=json.load(open('/tmp/kt/gem/designs.json')); D=[d for d in D if d['id'].split()[1] in ('running','birdwatching')]
B2='Minimal continuous line drawing in clean black lines. For women, men and families, birthdays and holidays.'
new=[]
for k,(fn,word,mot,aud,look,w2,t4) in M.items():
    m=thick(cut_la(fn)); m0=m
    b1=mot[0].upper()+mot[1:]+f'. Elegant minimal design for {aud}.'
    def add(lay,title,b,wd,pre):
        desc=pre+mot[0].upper()+mot[1:]+f'. A minimal line art design for {aud}, with a clean look for {look} and everyday style.'
        ws=re.findall(r'[a-z]+',title.lower()); assert len(ws)==len(set(ws)) and len(title)<=60 and len(desc)>=75,title
        new.append(dict(id=f'GEM {k} lineart L{lay} H',src=fn,layout=lay,word=wd,shade='H',title=title,b1=b,b2=B2,desc=desc,_m=m))
    add(4,t4,b1,'','')
    add(1,L1T[k],f'I love {word.lower()} with a red heart above a {mot}. Elegant design for {aud}.',word,f'I love {word.lower()}. ')
    if w2: add(2,L2T[k],f'{w2} - '+b1,w2,f'{w2}. ')
def block_la(layout,m,word):
    if layout==4: return fitw(m,2350)
    if layout==2: g=fitw(m,2200); t=distress(fitw(text_img(word,INK),1800 if len(word)>8 else 1500)); return stackv([g,t],140)
    if layout==1:
        g=fitw(m,2200); hi=text_img('I',INK,820); hh=heart(hi.height*0.95, RED)
        row=Image.new('RGBA',(hi.width+hh.width+60,max(hi.height,hh.height)),(0,0,0,0)); row.alpha_composite(hi,(0,(row.height-hi.height)//2)); row.alpha_composite(hh,(hi.width+60,(row.height-hh.height)//2))
        top=distress(stackv([row,text_img(word,INK)],60)); top=fitw(top,min(2600,max(1400,top.width)))
        return stackv([top,g],160)
for d in new:
    bl=block_la(d['layout'],d.pop('_m'),d['word'])
    tee=place(bl,4500,5400,3550); hood=place(bl,4500,4050,4050-590-150)
    tee.save(OUT+d['id']+'.png',optimize=True); hood.save(OUT+d['id']+'_hoodie.png',optimize=True)
    pv=Image.new('RGB',(4500,5400),(212,212,214)); pv.paste(tee,(0,0),tee); pv.resize((1500,1800)).save(OUT+d['id'].replace(' ','_')+'.jpg',quality=85)
    print(d['id'],bl.size,d['title'])
json.dump(D+new,open('/tmp/kt/gem/designs_all.json','w'),ensure_ascii=False); print(len(D+new))
