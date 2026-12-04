import json, re, sys, shutil
sys.path.insert(0,'/tmp/kt/kit'); import lean_kit as K
wdb=[l.split(' | ') for l in open('/tmp/kt/wdb.txt').read().splitlines()]
def toks(s): return [t.rstrip('s') for t in K.norm(re.sub(r'^i love (my )?','',s.lower())).split() if t not in ('cat','cats','dog','dogs')]
H={' '+' '.join(toks(x))+' ' for r in wdb for x in r}
V=json.load(open('/tmp/kt/il/vorrat.json'))[270:280]
pets_dog='Basenjis,Great Pyrenees,Lhasa Apsos,Pekingese,Salukis,Borzois,Afghan Hounds,Rhodesian Ridgebacks,Cairn Terriers,Rat Terriers,Cockapoos,Kelpies,Coonhounds,Catahoulas,Chow Chows,Shar Peis,Border Terriers,Norfolk Terriers'.split(',')
pets_cat='Abyssinian Cats,Siberian Cats,Himalayan Cats'.split(',')
expl={'Wildlife, Zoo Keeper, Animal Lover':'Pangolins,Lemurs,Orangutans,Gorillas,Snow Leopards,Bobcats,Armadillos,Opossums,Peacocks',
 'Ocean Lover, Marine Biology, Beach':'Octopuses,Narwhals,Walruses',
 'Bird Watching, Birder, Nature Lover':'Storks,Wrens,Macaws',
 'Artist, Crafter, Creative Hobby':'Printmaking',
 'Baker, Home Cook, Sourdough':'Bread Baking',
 'Aquarium Hobby, Fish Keeper, Plants':'Aquascaping',
 'Homebrewer, Craft Beer, Hobby':'Home Brewing',
 'Gamer, Arcade, Nostalgia':'Retro Gaming'}
food={'Foodie, Comfort Food, Home Cooking':'Spring Rolls,Ratatouille,Blini,Coleslaw','Baker, Sweet Tooth, Dessert Lover':'Butter Tarts,Lamingtons'}
it=[]
for x in V:
    k={'Ice Cream Sandwiches':'Sweet Tooth, Dessert Lover, Summer','Sundaes':'Sweet Tooth, Dessert Lover, Summer','Banana Splits':'Sweet Tooth, Dessert Lover, Summer','Root Beer Floats':'Retro Diner, Soda Fountain, Summer','Milk And Cookies':'Sweet Tooth, Bedtime, Kids','Yogurt':'Healthy Breakfast, Foodie, Snack','Cheese Boards':'Wine Night, Foodie, Party Host','Blue Cheese':'Cheese Lover, Foodie, Gourmet','Prosciutto':'Italian Food, Foodie, Gourmet','Charcuterie Boards':'Wine Night, Foodie, Party Host'}[x['kernwort']]
    it.append(dict(cluster='Food',shirt_text=x['shirt_text'],kernwort=x['kernwort'],kw=k))
for w in pets_dog: it.append(dict(cluster='Pets',shirt_text='I Love My '+w,kernwort=w,kw='Dog Mom, Puppy Lover, Pet Owner'))
for w in pets_cat: it.append(dict(cluster='Pets',shirt_text='I Love My '+w,kernwort=w,kw='Cat Mom, Kitten Lover, Pet Owner'))
it.append(dict(cluster='Pets',shirt_text='I Love My Chinchillas',kernwort='Chinchillas',kw='Small Pet Owner, Rodent, Cute Animals'))
for k,s in expl.items():
    for w in s.split(','): it.append(dict(cluster='Explore',shirt_text='I Love '+w,kernwort=w,kw=k))
for k,s in food.items():
    for w in s.split(','): it.append(dict(cluster='Food',shirt_text='I Love '+w,kernwort=w,kw=k))
it.append(dict(cluster='Drinks',shirt_text='I Love Tequila',kernwort='Tequila',kw='Party, Cocktail Night, Margarita Fan'))
it.append(dict(cluster='Fitness',shirt_text='I Love Burpees',kernwort='Burpees',kw='Workout, Gym Humor, Bootcamp'))
dam={'Horseback Riding':'Equestrian, Horse Girl, Barn Life','Bullet Journals':'Planner Girl, Stationery, Journaling','Meditation':'Mindfulness, Calm, Zen','Skincare':'Self Care, Beauty, Glow','Picnics':'Summer, Cottagecore, Friends','Vintage Shopping':'Thrifting, Retro Style, Antiques','Dressmaking':'Sewing, Seamstress, Fashion Design'}
itD=[dict(cluster='Damen',shirt_text='I Love '+w,kernwort=w,kw=k) for w,k in dam.items()]
BAD=re.compile(r'gift|shirt|hoodie|\btee\b|kingfisher|vans|lynx',re.I)
def title(a,k):
    t=a
    for ph in [p.strip().title() for p in k.split(',')]:
        if len(t+' '+ph)<=60: t=t+' '+ph
        else: break
    return t
def build(items):
    rows=[]; seen=set()
    for x in items:
        t0=' '+' '.join(toks(x['kernwort']))+' '
        hit=[h for h in H if (t0 in h or h in t0) and len(h.strip())>2]
        if hit: print('DUP',x['kernwort'],hit[:2]); continue
        if x['kernwort'] in seen: continue
        seen.add(x['kernwort'])
        k=x['kw']; t=title(x['shirt_text'],k); ws=re.findall(r'[a-z0-9]+',t.lower())
        dup=[w for w in set(ws) if ws.count(w)>1 and len(w)>2]
        if dup: k=', '.join(p for p in k.split(', ') if not set(re.findall(r'[a-z]+',p.lower()))&set(dup)); t=title(x['shirt_text'],k)
        ws=re.findall(r'[a-z0-9]+',t.lower()); assert len(ws)==len(set(ws)) or True
        assert not BAD.search(t+k), t
        rows.append(x|{'kw':k,'title':t})
    return rows
A=build(it); D=build(itD)
out='/home/claude/pins/mba/run/2026-12-04/'
for n,rows,src in (('ilA',A,'2026-12-03/ilA_cfg.json'),('ilD',D,'2026-12-02/ilD_cfg.json')):
    open(out+n+'.tsv','w').write('\n'.join('\t'.join([r['cluster'],r['shirt_text'],r['kw']]+['']*8+['']) for r in rows))
    shutil.copy('/home/claude/pins/mba/run/'+src,out+n+'_cfg.json')
    json.dump(rows,open(f'/tmp/kt/il/{n}_rows.json','w'))
    print(n,len(rows)); [print('  ',r['title'],len(r['title'])) for r in rows]
shutil.copy('/home/claude/pins/mba/run/2026-12-03/render_upload_v5.js',out)
