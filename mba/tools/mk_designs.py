import json, re
M={
'babysanta':dict(src='xmas_babysanta_doodle.jpg',topic='Cute baby Santa doodle in a red Santa suit with white fur trim, black belt and a blue pacifier',
  aud='babies, toddlers, first Christmas photos and matching family looks',kw='Christmas, baby Santa, holiday',
  t4='Cute Baby Santa Doodle Christmas Pacifier Holiday Kids'),
'pinguin':dict(src='xmas_pinguin_doodle.jpg',topic='Cute doodle penguin in a cozy knit hat with pom pom and a striped scarf',
  aud='penguin lovers, kids, families and snowy winter days',kw='Christmas, winter, penguin',
  t4='Cute Christmas Penguin Winter Hat Scarf Doodle Holiday'),
'schlager':dict(src='top_schlager_doodle.jpg',topic='Happy doodle dog in a striped sweater dancing under a sparkling disco ball',minsize=150,
  aud='Schlager fans, party people, dancers and music lovers',kw='Schlager party, disco, dancing',
  t4='Schlager Party Dancing Dog Disco Ball Doodle Funny Music'),
'spaghetti':dict(src='top_spaghetti_doodle.jpg',topic='Cute orange doodle cat holding a fork with spaghetti and tomato sauce',
  aud='pasta lovers, cat moms, foodies and Italian food fans',kw='pasta, spaghetti, cat',
  t4='Cute Cat Eating Spaghetti Pasta Doodle Funny Foodie Kitty'),
'alligator':dict(src='top_alligator_doodle.jpg',topic='Cute green doodle alligator standing and waving with a big smile',
  aud='kids, reptile fans, Florida lovers and everyone who says later gator',kw='alligator, gator, reptile',
  t4='Cute Alligator Doodle Waving Gator Funny Reptile Kids'),
'running':dict(src='top_running_doodle.jpg',topic='Funny doodle turtle runner with sweatband and colorful running sneakers',minsize=150,
  aud='runners, joggers, slow runners, marathon and run club members',kw='running, jogging, marathon',
  t4='Funny Turtle Runner Doodle Slow Running Jogger Marathon'),
'birdwatching':dict(src='top_birdwatching_doodle.jpg',topic='Cute brown doodle owl wearing binoculars around its neck',
  aud='bird watchers, birders, nature lovers and hikers',kw='bird watching, birder, owl',
  t4='Owl With Binoculars Bird Watching Doodle Birder Nature')}
PLAN=[('babysanta',4,'H',''),('babysanta',4,'D',''),('babysanta',2,'H','Ho Ho Ho'),('babysanta',2,'D','Ho Ho Ho'),
 ('pinguin',4,'D',''),('pinguin',2,'H','Chill Vibes'),('pinguin',2,'D','Chill Vibes'),
 ('schlager',1,'H','Schlager'),('schlager',4,'H',''),('schlager',4,'D',''),
 ('spaghetti',1,'H','Spaghetti'),('spaghetti',4,'H',''),('spaghetti',4,'D',''),
 ('alligator',4,'H',''),('alligator',4,'D',''),('alligator',2,'H','Later Alligator'),('alligator',2,'D','Later Alligator'),
 ('running',1,'H','Running'),('running',4,'H',''),('running',4,'D',''),
 ('birdwatching',1,'H','Bird Watching'),('birdwatching',4,'H',''),('birdwatching',4,'D','')]
def mktitle(base, extra):
    t=base
    if extra:
        t=extra+' '+base; ws=[]; out=[]
        for w in t.split():
            if w.lower() in ws: continue
            ws.append(w.lower()); out.append(w)
        t=' '.join(out)
        while len(t)>60: t=' '.join(t.split()[:-1])
    return t
D=[]
for k,lay,sh,word in PLAN:
    m=M[k]; pre={1:'I Love '+word,2:word,4:''}[lay]
    t=mktitle(m['t4'],pre)
    lead={1:f'I love {word.lower()} with a red heart above a ',2:f'{word} - ',4:''}[lay]
    b1=(lead+m['topic'][0].lower()+m['topic'][1:] if lay==1 else lead+m['topic'])+'. Sweet design for '+m['aud']+'.'
    b2='Hand drawn cartoon style with bold outlines and warm colors'+(', on a clean sticker outline' if sh=='D' else '')+'. For women, men, kids and families, birthdays and holidays.'
    ds=(f'{word}. ' if lay in (1,2) and lay==2 else ('I love '+word.lower()+'. ' if lay==1 else ''))+m['topic']+'. A cute doodle illustration for '+m['aud']+', with a fun look for '+m['kw']+' and everyday style.'
    for s in (t,b1,b2,ds): assert not re.search(r'gift|geschenk|shirt|hoodie|\btee\b|\bmug\b',s,re.I),s
    ws=re.findall('[a-z]+',t.lower()); assert len(ws)==len(set(ws)),t; assert len(t)<=60 and len(ds)>=75 and len(b1)<=256 and len(b2)<=256
    D.append(dict(id=f'GEM {k} L{lay} {sh}',src=m['src'],minsize=m.get('minsize',400),layout=lay,shade=sh,word=word,title=t,b1=b1,b2=b2,desc=ds))
json.dump(D,open('/tmp/kt/gem/designs.json','w'),indent=0)
for d in D: print(d['id'],'|',d['title'],len(d['title']),len(d['desc']))
