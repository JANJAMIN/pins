import json, re, os, csv
from PIL import Image
src=open('/home/claude/pins/mba/tools/gem_1203.py').read(); exec(src[:src.index('D=json.load')])
OUT='/tmp/kt/gem6/out/'
# key:(file,style,word,motif,audience,look,title4,L2word,with_L1)
M={'synth':('top_synth_vintage.jpg','vintage','Synth','vintage analog synthesizer with wooden side panels and knobs','synth players, music producers and keyboard nerds','analog synths, electronic music, studio days','Analog Synthesizer Vintage Retro Keyboard Music Producer','Analog Soul',True),
 'tiger':('karneval_tiger.jpg','doodle','Tiger','cute smiling tiger face with little paws','kids, animal lovers and carnival fans','tigers, costume parties, fancy dress','Cute Tiger Face Doodle Kawaii Animal Costume Carnival','Easy Tiger',False),
 'cow':('karneval_kuh.jpg','doodle','Cow','cute smiling cow face with tiny horns','farm lovers, kids and carnival fans','cows, farm life, costume parties','Cute Cow Face Doodle Kawaii Farm Animal Costume Carnival','Moo Crew',False),
 'ladybug':('karneval_marienkaefer.jpg','doodle','Ladybug','cute smiling ladybug with black dots','kids, garden lovers and carnival fans','ladybugs, spring garden, costume parties','Cute Ladybug Doodle Kawaii Bug Garden Costume Carnival','Lucky Bug',False),
 'seagull':('kueste_moewe_doodle.jpg','doodle','Seagull','cheeky seagull holding a big stolen sandwich','beach lovers, sailors and coastal town fans','seagulls, seaside trips, beach humor','Funny Seagull Stealing Sandwich Doodle Beach Coastal Bird','Snack Thief',False),
 'seal':('kueste_robbe_doodle.jpg','doodle','Seal','cute seal pup wearing a cozy knit beanie','ocean lovers, kids and coastal town fans','seals, North Sea trips, cozy winter days','Cute Seal Pup Beanie Doodle Ocean Animal Coastal Winter','Stay Cozy',False)}
STY={'vintage':'Retro vintage illustration with halftone texture and warm colors','doodle':'Cute hand drawn doodle illustration with bold outlines and soft colors'}
def uniq(t):
    s=[];o=[]
    for w in t.split():
        if w.lower() not in s: s.append(w.lower()); o.append(w)
    t=' '.join(o)
    while len(t)>60: t=t.rsplit(' ',1)[0]
    return t
D=[]
for k,(fn,sty,word,mot,aud,look,t4,w2,l1) in M.items():
    def mk(lay,shade,title,b1,wd=''):
        b2=STY[sty]+(', on a clean sticker outline' if shade=='D' else '')+'. For women, men, kids and families, birthdays and holidays.'
        pre=(f'I love {word.lower()}. ' if lay==1 else (f'{wd}. ' if lay==2 else ''))
        desc=pre+f'{mot[0].upper()+mot[1:]}. A {sty} illustration for {aud}, with a fun look for {look} and everyday style.'
        ws=re.findall(r'[a-z]+',title.lower()); dup=[w for w in set(ws) if ws.count(w)>1]
        assert len(title)<=60 and len(desc)>=75 and not dup,(title,dup)
        assert not re.search(r'gift|shirt|hoodie|\btee\b',title+b1+b2+desc,re.I)
        D.append(dict(id=f'GEM {k} {sty} L{lay} {shade}',src=fn,layout=lay,word=wd,shade=shade,title=title,b1=b1,b2=b2,desc=desc))
    b1=f'{mot[0].upper()+mot[1:]} in a {sty} style. Fun design for {aud}.'
    if l1: mk(1,'H',uniq('I Love '+word+' '+t4),f'I love {word.lower()} with a red heart above a {mot}. Fun design for {aud}.',word)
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
json.dump(D,open('/tmp/kt/gem6/designs.json','w'),ensure_ascii=False)
# CSV aus Vorlage 05.12.
T=list(csv.reader(open('/home/claude/pins/mba/cut/2026-12-05/2026-12-05_3_Gemini-MashedPotato-GingerAle-PaoDeQueijo-WaterRats-Earth_22D.csv',encoding='utf-8-sig')))
h=T[0]; I={c:i for i,c in enumerate(h)}
tpl={s:[r for r in T[1:] if r[0]==f'GEM gingerale vintage L2 {s}'] for s in 'HD'}
out=[]
for d in D:
    for r in tpl[d['shade']]:
        x=list(r); x[0]=d['id']; x[I['ARTWORK FILE NAME 1']]=d['id']+('_hoodie.png' if r[I['ARTWORK FILE NAME 1']].endswith('_hoodie.png') else '.png')
        x[I['DESIGN TITLE']]=d['title']; x[I['FEATURE BULLET 1']]=d['b1']; x[I['FEATURE BULLET 2']]=d['b2']; x[I['DESCRIPTION']]=d['desc']; out.append(x)
with open('/tmp/kt/gem6/gem.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f,lineterminator='\r\n'); w.writerow(h); w.writerows(out)
print(len(D),'designs',len(out),'products')
