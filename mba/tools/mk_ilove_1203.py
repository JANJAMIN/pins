import json, re, sys
sys.path.insert(0,'/tmp/kt/kit'); import lean_kit as K
V=json.load(open('/tmp/kt/il/vorrat.json')); sel=V[170:230]
wdb=[l.split(' | ') for l in open('/tmp/kt/wdb.txt').read().splitlines()]
have={K.norm(re.sub(r'^i love (my )?','',x.lower())).rstrip('s') for r in wdb for x in r}
src='/home/claude/pins/mba/run/2026-12-02/'
A=json.load(open(src+'ilA_cfg.json'))
G={'reptile':({'Corn Snakes','Ball Pythons','Tarantulas'},'Reptile Keeper, Exotic Pet, Herp Lover'),
 'aqua':({'Hermit Crabs','Koi Fish','Bettas','Shrimp Tanks'},'Aquarium Hobby, Fish Keeper, Aquascaping'),
 'farm':({'Turkeys','Mini Pigs'},'Backyard Farm, Homestead, Farmer'),
 'dog':({'Sheepdogs'},'Dog Mom, Herding Breed, Farm Life'),
 'birds':({'Robins','Hawks','Crows','Magpies','Woodpeckers','Seagulls','Penguins'},'Bird Watching, Birder, Nature Lover'),
 'bugs':({'Ladybugs','Bumblebees','Moths','Fireflies','Snails','Toads'},'Garden Lover, Nature, Cute Critters'),
 'sea':({'Jellyfish','Whales'},'Ocean Lover, Marine Biology, Beach'),
 'safari':({'Koalas','Kangaroos','Quokkas','Meerkats','Giraffes','Elephants','Hippos','Rhinos','Zebras','Lions','Tigers','Cheetahs'},'Safari, Zoo Keeper, Animal Lover'),
 'sky':({'Moon Phases','Full Moon','Meteor Showers'},'Stargazing, Astronomy, Night Sky'),
 'land':({'Sand Dunes','Mountain Lakes'},'Hiking, Outdoors, Adventure, Travel'),
 'plants':({'Pine Trees','Oak Trees','Cherry Blossoms','Ferns','Moss'},'Plant Lover, Botany, Forest, Hiking'),
 'food':({'Pineapple'},'Tropical Fruit, Summer, Foodie')}
def kw(k):
    for s,v in G.values():
        if k in s: return v
    return 'Wildlife, Forest Animals, Nature Lover'
def title(a,k):
    t=a
    for ph in [p.strip().title() for p in k.split(',')]:
        if len(t+' '+ph)<=60: t=t+' '+ph
        else: break
    return t
rows=[]; skip=[]
for x in sel:
    n=K.norm(x['kernwort']).rstrip('s')
    if n in have: skip.append(x['shirt_text']); continue
    a=x['shirt_text']; k=kw(x['kernwort']); t=title(a,k); ws=re.findall(r'[a-z0-9]+',t.lower())
    dup=[w for w in set(ws) if ws.count(w)>1 and len(w)>2]
    if dup: k=', '.join(p for p in k.split(', ') if not set(re.findall(r'[a-z]+',p.lower()))&set(dup)); t=title(a,k)
    assert not re.search(r'gift|shirt|hoodie|\btee\b',t+k,re.I)
    rows.append(x|{'kw':k,'title':t})
print('skip',skip)
out='/home/claude/pins/mba/run/2026-12-03/'
open(out+'ilA.tsv','w').write('\n'.join('\t'.join([r['cluster'],r['shirt_text'],r['kw']]+['']*8+['']) for r in rows))
json.dump(A,open(out+'ilA_cfg.json','w'),ensure_ascii=False)
import shutil; shutil.copy(src+'render_upload_v5.js',out)
print(len(rows)); [print('  ',r['title'],len(r['title'])) for r in rows]
json.dump(rows,open('/tmp/kt/il/rows_sel.json','w'))
