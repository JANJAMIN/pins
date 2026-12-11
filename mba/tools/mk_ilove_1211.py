import json, re, sys, shutil, os
sys.path.insert(0,'/tmp/kt/kit'); import lean_kit as K
wdb=[l.split(' | ') for l in open('/tmp/kt/wdb.txt').read().splitlines()]
def toks(s): return [t.rstrip('s') for t in K.norm(re.sub(r'^i love (my )?','',s.lower())).split() if t not in ('cat','cats','dog','dogs')]
H={' '+' '.join(toks(x))+' ' for r in wdb for x in r[1:]}
# Kandidaten aus cand_1211.py; Markencheck/Risiko gestrichen: Harriers (Vereinsname), Highlander Cats (Film-Franchise), Galentines (TV-Begriff)
dogs='Bracco Italianos,Greater Swiss Mountain Dogs,Kuvasz,Hovawarts,Landseers,Wirehaired Pointing Griffons,Finnish Spitz,Berger Picards,Bouviers,Tervurens,Groenendaels,Lakeland Terriers,Welsh Terriers,Parson Russells,Tibetan Terriers,Chinooks'.split(',')
cats='Sokoke Cats,Selkirk Rex Cats,Exotic Shorthairs,Cymric Cats,Chausie Cats,Donskoy Cats,Tortoiseshell Cats'.split(',')
expl={'Wildlife, Animal Lover, Nature Fan':'Skunks,Bats,Pine Martens,Wild Boars',
 'Bug Lover, Garden Insects, Nature Kids':'Damselflies,Grasshoppers',
 'Bird Watching, Birder, Backyard Birds':'Mallards,Nuthatches,Swallows,Grouse',
 'Performer, Stage Life, Showtime':'Ventriloquism,Puppetry,Stand Up Comedy',
 'Outdoor Adventure, Nature Walks, Explorer':'Weather Watching,Gem Mining,Gold Panning,Tide Pooling',
 'Maker, Hobby Workshop, DIY Fan':'Model Ships,Drones,Soldering',
 'Programmer, Developer, Computer Nerd':'Coding',
 'Artist, Painter, Art Studio':'Acrylic Pouring,Charcoal Drawing',
 'Pitmaster, Backyard Cookout, Grill Master':'Smoking Meat,Grilling',
 'Camp Cook, Outdoor Kitchen, Campfire Food':'Dutch Oven Cooking',
 'Foodie, Home Cooking, Comfort Food':'Gazpacho,Pita Bread,Tzatziki,Fried Okra,Ciabatta',
 'Cocktail Hour, Home Bar, Mixology':'Grappa,Ouzo,Pisco Sours,Caipirinhas,Bloody Marys,Moscow Mules',
 'Summer Drink, Picnic, Backyard Party':'Limeade',
 'Eighties Music, Retro Sound, Synth Pop':'New Wave'}
CL={'Foodie, Home Cooking, Comfort Food':'Food','Pitmaster, Backyard Cookout, Grill Master':'Food','Camp Cook, Outdoor Kitchen, Campfire Food':'Food',
    'Cocktail Hour, Home Bar, Mixology':'Drinks','Summer Drink, Picnic, Backyard Party':'Drinks','Eighties Music, Retro Sound, Synth Pop':'Music'}
dam={'Manicures':'Nail Tech, Beauty Lover, Spa Day','Gratitude Journals':'Journaling, Mindful Living, Self Care','Floristry':'Florist, Flower Shop, Bouquet Lover',
     'Recipe Cards':'Home Baker, Family Recipes, Kitchen Lover','Cookbooks':'Home Cook, Foodie, Recipe Collector','Paint And Sip':'Girls Night, Art Party, Wine Lover',
     'Gardenias':'Flower Lover, Gardener, Floral Style','Camellias':'Flower Lover, Gardener, Southern Garden','Sweet Peas':'Cottage Garden, Flower Lover, Gardener',
     'Foxgloves':'Cottage Garden, Wildflowers, Gardener','Hollyhocks':'Cottage Garden, Flower Lover, Vintage Garden'}
it=[dict(cluster='Pets',shirt_text='I Love My '+w,kernwort=w,kw='Dog Mom, Puppy Lover, Pet Owner') for w in dogs]
it+=[dict(cluster='Pets',shirt_text='I Love My '+w,kernwort=w,kw='Cat Mom, Kitten Lover, Pet Owner') for w in cats]
for k,s in expl.items(): it+=[dict(cluster=CL.get(k,'Explore'),shirt_text='I Love '+w,kernwort=w,kw=k) for w in s.split(',')]
itD=[dict(cluster='Damen',shirt_text='I Love '+w,kernwort=w,kw=k) for w,k in dam.items()]
def title(a,k):
    t=a
    for ph in [p.strip().title() for p in k.split(',')]:
        if len(t+' '+ph)<=60: t=t+' '+ph
        else: break
    return t
def build(items):
    rows=[]
    for x in items:
        t0=' '+' '.join(toks(x['kernwort']))+' '
        if any((t0 in h or h in t0) and len(h.strip())>2 for h in H): print('DUP',x['kernwort']); continue
        k=x['kw']; t=title(x['shirt_text'],k); ws=re.findall(r'[a-z0-9]+',t.lower())
        dup=[w for w in set(ws) if ws.count(w)>1 and len(w)>2]
        if dup: k=', '.join(p for p in k.split(', ') if not set(re.findall(r'[a-z]+',p.lower()))&set(dup)); t=title(x['shirt_text'],k)
        ws=re.findall(r'[a-z0-9]+',t.lower()); assert not [w for w in set(ws) if ws.count(w)>1 and len(w)>2], t
        assert not re.search(r'gift|geschenk|cadeau|regalo|shirt|hoodie|\btee\b',t+k,re.I), t
        rows.append(x|{'kw':k,'title':t})
    return rows
A=build(it); D=build(itD)
out='/home/claude/pins/mba/run/2026-12-11/'; os.makedirs(out,exist_ok=True); os.makedirs('/tmp/kt/il',exist_ok=True)
for n,rows,src in (('ilA',A,'2026-12-09/ilA_cfg.json'),('ilD',D,'2026-12-09/ilD_cfg.json')):
    open(out+n+'.tsv','w').write('\n'.join('\t'.join([r['cluster'],r['shirt_text'],r['kw']]+['']*8+['']) for r in rows))
    shutil.copy('/home/claude/pins/mba/run/'+src,out+n+'_cfg.json'); json.dump(rows,open(f'/tmp/kt/il/{n}11_rows.json','w'))
    print(n,len(rows)); [print('  ',r['title'],len(r['title'])) for r in rows if len(r['title'])<32 or len(r['title'])>58]
