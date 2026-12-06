import json, re, sys, shutil, os
sys.path.insert(0,'/tmp/kt/kit'); import lean_kit as K
wdb=[l.split(' | ') for l in open('/tmp/kt/wdb.txt').read().splitlines()]
def toks(s): return [t.rstrip('s') for t in K.norm(re.sub(r'^i love (my )?','',s.lower())).split() if t not in ('cat','cats','dog','dogs')]
H={' '+' '.join(toks(x))+' ' for r in wdb for x in r}
dogs='Toy Fox Terriers,Flat Coated Retrievers,Chesapeake Bay Retrievers,Schnoodles,Chiweenies,Morkies,Goldadors,Lurchers,Kooikerhondjes,Jindos,Thai Ridgebacks,Pumis,Patterdales,Manchester Terriers,Parson Terriers'.split(',')
cats='Cornish Rex Cats,Manx Cats,Chartreux Cats,Ocicats,Somali Cats,Peterbalds'.split(',')
small={'Degus':'Small Pet Owner, Rodent, Cute Animals','Hognose Snakes':'Reptile Keeper, Herp Lover, Pet Owner','Bantams':'Chicken Keeper, Backyard Flock, Farm Life'}
expl={'Wildlife, Zoo Keeper, Animal Lover':'Salamanders,Iguanas,Cassowaries,Emus,Tasmanian Devils,Numbats,Yaks,Mongooses,Dormice,Moles',
 'Bird Watching, Birder, Nature Lover':'Goldfinches,Cedar Waxwings,Spoonbills,Egrets',
 'Stargazing, Astronomy, Night Sky':'Galaxies,Nebulas,Eclipses,Meteorites,Comets',
 'Rock Hound, Geology, Collector':'Crystals,Gemstones,Minerals,Geysers',
 'Camping, Outdoor Adventure, Nature':'Campfires,Hammocks,Sailboats,Canal Boats',
 'Home Cook, Homestead, Preserving':'Canning','Family History, Research, Heritage':'Genealogy','Magician, Card Tricks, Illusions':'Magic Tricks'}
dam={'Stationery':'Planner Girl, Journaling, Paper Lover','Hair Bows':'Coquette, Girly Aesthetic, Hair Style','Pearls':'Classy, Vintage Style, Elegant','Vintage Dresses':'Retro Fashion, Thrifting, Vintage Style',
 'Lilacs':'Flower Lover, Garden, Spring','Daisies':'Flower Lover, Wildflowers, Spring','Ranunculus':'Flower Lover, Florist, Spring','Cottage Gardens':'Gardener, Cottagecore, Flower Lover','Library Cards':'Bookworm, Reader, Book Club'}
it=[dict(cluster='Pets',shirt_text='I Love My '+w,kernwort=w,kw='Dog Mom, Puppy Lover, Pet Owner') for w in dogs]
it+=[dict(cluster='Pets',shirt_text='I Love My '+w,kernwort=w,kw='Cat Mom, Kitten Lover, Pet Owner') for w in cats]
it+=[dict(cluster='Pets',shirt_text='I Love My '+w,kernwort=w,kw=k) for w,k in small.items()]
for k,s in expl.items(): it+=[dict(cluster='Explore',shirt_text='I Love '+w,kernwort=w,kw=k) for w in s.split(',')]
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
        assert not re.search(r'gift|shirt|hoodie|\btee\b',t+k,re.I), t
        rows.append(x|{'kw':k,'title':t})
    return rows
A=build(it); D=build(itD)
out='/home/claude/pins/mba/run/2026-12-06/'; os.makedirs(out,exist_ok=True)
for n,rows,src in (('ilA',A,'2026-12-04/ilA_cfg.json'),('ilD',D,'2026-12-04/ilD_cfg.json')):
    open(out+n+'.tsv','w').write('\n'.join('\t'.join([r['cluster'],r['shirt_text'],r['kw']]+['']*8+['']) for r in rows))
    shutil.copy('/home/claude/pins/mba/run/'+src,out+n+'_cfg.json'); json.dump(rows,open(f'/tmp/kt/il/{n}6_rows.json','w'))
    print(n,len(rows)); [print('  ',r['title'],len(r['title'])) for r in rows if len(r['title'])<32 or len(r['title'])>58]
shutil.copy('/home/claude/pins/mba/run/2026-12-05/render_upload_v5.js',out)
