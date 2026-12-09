import json, re, sys, shutil, os
sys.path.insert(0,'/tmp/kt/kit'); import lean_kit as K
wdb=[l.split(' | ') for l in open('/tmp/kt/wdb.txt').read().splitlines()]
def toks(s): return [t.rstrip('s') for t in K.norm(re.sub(r'^i love (my )?','',s.lower())).split() if t not in ('cat','cats','dog','dogs')]
H={' '+' '.join(toks(x))+' ' for r in wdb for x in r[1:]}
dogs='Cirnecos,Podengos,Schapendoes,Drentsche Patrijshonds,Stabyhouns,Markiesjes,Saarloos Wolfdogs,Dandie Dinmonts,Small Munsterlanders,Curly Coated Retrievers,American Leopard Hounds,Grand Basset Griffons,Norrbottenspets,Lowchens,Biewer Terriers,Prague Ratters'.split(',')
cats='Turkish Vans,Turkish Angoras,Egyptian Maus,Snowshoe Cats,American Curls,Japanese Bobtails,Pixie Bob Cats,Oriental Shorthairs'.split(',')
expl={'Bug Lover, Garden Insects, Nature Kids':'Honeybees,Ladybirds,Glow Worms,Ants,Earthworms',
 'Wildlife, Animal Lover, Nature Fan':'Hares,Pheasants,Cockatoos,Vultures',
 'Marine Biology, Ocean Life, Sea Creatures':'Anglerfish,Sea Urchins,Nudibranchs',
 'Wildflowers, Gardening, Spring Blooms':'Snowdrops,Bluebells,Daffodils,Poppies,Dandelions',
 'Outdoor Adventure, Nature Walks, Hiking':'Clouds,Rainbows,Meadows,Rainforests,Creeks',
 'Spelunking, Cave Explorer, Underground Adventure':'Caving',
 'Foodie, Home Cooking, Comfort Food':'Fajitas,Dal,Couscous,Pasties,Trifle,Spaetzle,Maple Syrup,Cheddar,Ravioli,Carbonara,Antipasto,Calzones',
 'Musician, Band Member, Music Lover':'Double Bass',
 'Hip Hop Head, Old School Beats, Music Lover':'Boom Bap',
 'Retro Sound, Nineties Kid, Cassette Lover':'Mixtapes',
 'Cocktail Hour, Home Bar, Mixology':'Old Fashioneds,Negronis',
 'Juice Lover, Breakfast Drink, Holiday Brunch':'Cranberry Juice'}
CL={'Foodie, Home Cooking, Comfort Food':'Food','Musician, Band Member, Music Lover':'Music','Hip Hop Head, Old School Beats, Music Lover':'Music','Retro Sound, Nineties Kid, Cassette Lover':'Music','Cocktail Hour, Home Bar, Mixology':'Drinks','Juice Lover, Breakfast Drink, Holiday Brunch':'Drinks'}
dam={'Cottagecore':'Cozy Aesthetic, Country Living, Vintage Style','Fall Leaves':'Autumn Walks, Cozy Season, Pumpkin Spice','Hair Braids':'Hairstylist, Braiding, Beauty Lover','Perfume':'Fragrance Lover, Beauty Fan, Scent Collector','Lipstick':'Makeup Artist, Beauty Lover, Girly Style','Handbags':'Purse Lover, Fashionista, Accessory Fan','Paper Crafts':'Crafty Mom, Scrapbook Fan, DIY Lover','Letter Writing':'Snail Mail, Stationery Lover, Handwritten Notes','Pen Pals':'Snail Mail, Letter Lover, Friendship','Mystery Novels':'Bookworm, Book Club, Crime Fiction Reader'}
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
        assert not re.search(r'gift|geschenk|shirt|hoodie|\btee\b',t+k,re.I), t
        rows.append(x|{'kw':k,'title':t})
    return rows
A=build(it); D=build(itD)
out='/home/claude/pins/mba/run/2026-12-09/'; os.makedirs(out,exist_ok=True)
for n,rows,src in (('ilA',A,'2026-12-08/ilA_cfg.json'),('ilD',D,'2026-12-08/ilD_cfg.json')):
    open(out+n+'.tsv','w').write('\n'.join('\t'.join([r['cluster'],r['shirt_text'],r['kw']]+['']*8+['']) for r in rows))
    shutil.copy('/home/claude/pins/mba/run/'+src,out+n+'_cfg.json'); json.dump(rows,open(f'/tmp/kt/il/{n}9_rows.json','w'))
    print(n,len(rows)); [print('  ',r['title'],len(r['title'])) for r in rows if len(r['title'])<32 or len(r['title'])>58]
