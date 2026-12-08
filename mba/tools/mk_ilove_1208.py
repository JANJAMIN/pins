import json, re, sys, shutil, os
sys.path.insert(0,'/tmp/kt/kit'); import lean_kit as K
wdb=[l.split(' | ') for l in open('/tmp/kt/wdb.txt').read().splitlines()]
def toks(s): return [t.rstrip('s') for t in K.norm(re.sub(r'^i love (my )?','',s.lower())).split() if t not in ('cat','cats','dog','dogs')]
H={' '+' '.join(toks(x))+' ' for r in wdb for x in r[1:]}
dogs='Cesky Terriers,Lancashire Heelers,Norwegian Lundehunds,Spinone Italianos,Bergamascos,Otterhounds,Mountain Feists,Shikokus,Kishus,Swedish Vallhunds,Finnish Lapphunds,Beaucerons,Appenzellers,Kromfohrlanders,Eurasiers,Barbets'.split(',')
cats='Korat Cats,Havana Brown Cats,Nebelung Cats,Toygers,Lykoi Cats,Burmilla Cats'.split(',')
expl={'Rockhound, Geology, Crystal Collector':'Agates,Geodes,Amethyst',
 'Fossil Hunter, Paleontology, Dinosaur Fan':'Trilobites,Ammonites,Dinosaur Bones',
 'Beachcomber, Ocean, Seaside':'Beach Combing,Starfish,Sand Dollars,Coral Reefs,Mudlarking',
 'Hiking, Nature Walks, Outdoor Adventure':'Moorland,Salt Marshes,Fjords,Foggy Mornings,Moss,Toadstools',
 'Boating, Sailing, Water Travel':'Tall Ships,Narrowboats,Paddle Steamers',
 'Railroad Fan, Travel, Vintage Transport':'Steam Trains',
 'Aviation Fan, Airport, Pilot Life':'Plane Spotting',
 'Farm Life, Baby Animals, Animal Lover':'Ducklings,Goslings,Lambs,Foals,Piglets,Fawns',
 'Bird Watching, Birder, Nature Lover':'Swans,Sparrows,Starlings,Oystercatchers,Lapwings,Curlews,Gannets,Kestrels',
 'Wildlife, Zoo Keeper, Animal Lover':'Echidnas,Servals,Caracals,Ocelots,Anteaters,Stoats,Tadpoles'}
dam={'Sewing Circle':'Seamstress, Quilter, Crafty Friends','Bird Club':'Birding Ladies, Nature Walks, Bird Watching','Astrology':'Zodiac, Star Signs, Cosmic Girl','Baking Bread':'Home Baker, Sourdough Starter, Kitchen Queen'}
it=[dict(cluster='Pets',shirt_text='I Love My '+w,kernwort=w,kw='Dog Mom, Puppy Lover, Pet Owner') for w in dogs]
it+=[dict(cluster='Pets',shirt_text='I Love My '+w,kernwort=w,kw='Cat Mom, Kitten Lover, Pet Owner') for w in cats]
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
        ws=re.findall(r'[a-z0-9]+',t.lower()); assert not [w for w in set(ws) if ws.count(w)>1 and len(w)>2], t
        assert not re.search(r'gift|geschenk|shirt|hoodie|\btee\b',t+k,re.I), t
        rows.append(x|{'kw':k,'title':t})
    return rows
A=build(it); D=build(itD)
out='/home/claude/pins/mba/run/2026-12-08/'; os.makedirs(out,exist_ok=True)
for n,rows,src in (('ilA',A,'2026-12-07/ilA_cfg.json'),('ilD',D,'2026-12-07/ilD_cfg.json')):
    open(out+n+'.tsv','w').write('\n'.join('\t'.join([r['cluster'],r['shirt_text'],r['kw']]+['']*8+['']) for r in rows))
    shutil.copy('/home/claude/pins/mba/run/'+src,out+n+'_cfg.json'); json.dump(rows,open(f'/tmp/kt/il/{n}8_rows.json','w'))
    print(n,len(rows)); [print('  ',r['title'],len(r['title'])) for r in rows if len(r['title'])<32 or len(r['title'])>58]
