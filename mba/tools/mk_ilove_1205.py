import json, re, sys, shutil, os
sys.path.insert(0,'/tmp/kt/kit'); import lean_kit as K
wdb=[l.split(' | ') for l in open('/tmp/kt/wdb.txt').read().splitlines()]
def toks(s): return [t.rstrip('s') for t in K.norm(re.sub(r'^i love (my )?','',s.lower())).split() if t not in ('cat','cats','dog','dogs')]
H={' '+' '.join(toks(x))+' ' for r in wdb for x in r}
dogs='Pulis,Komondors,Briards,Entlebuchers,Wheatens,Bedlingtons,Brussels Griffons,Affenpinschers,Japanese Chins,Coton De Tulear,Lagotto Romagnolos,Keeshonds,Plott Hounds,Norwegian Elkhounds,Sheepadoodles,Aussiedoodles,Yorkipoos,Pomskies,Puggles,Schipperkes,Pharaoh Hounds,Skye Terriers'.split(',')
cats='Birman Cats,Burmese Cats,Tonkinese Cats,Devon Rex Cats,Bombay Cats,Ragamuffins'.split(',')
small={'Gerbils':'Small Pet Owner, Rodent, Cute Animals','Conures':'Parrot Owner, Bird Mom, Pet Lover','African Greys':'Parrot Owner, Bird Mom, Pet Lover'}
expl={'Wildlife, Zoo Keeper, Animal Lover':'Tapirs,Okapis,Aardvarks,Platypuses,Wallabies,Hyenas,Warthogs,Porcupines,Komodo Dragons,Chameleons,Roadrunners',
 'Ocean Lover, Marine Biology, Scuba':'Stingrays,Manta Rays,Belugas,Pufferfish,Clownfish',
 'Garden Lover, Bug Collector, Nature':'Praying Mantises',
 'Herbal Remedies, Gardener, Natural Living':'Herbalism','Home Cook, Kombucha, Homestead':'Fermenting','Ocean, Diver, Breath Hold':'Free Diving',
 'Wood Burning, Artist, Crafter':'Pyrography','Weather Nerd, Storm Chaser, Science':'Meteorology','Stargazing, Astronomy, Night Sky':'Constellations',
 'Railroad, Train Lover, Vintage':'Steam Engines','Kids, Backyard, Adventure':'Treehouses'}
dam={'Yarn Stores':'Knitter, Crochet, Fiber Arts','Teapots':'Tea Lover, Cottagecore, Cozy Home','Vintage China':'Tea Party, Antiques, Collector','Thrift Stores':'Thrifting, Secondhand, Retro Style',
 'Bookshops':'Bookworm, Reader, Book Club','Fountain Pens':'Stationery, Journaling, Writer','Washi Tape':'Planner Girl, Scrapbooking, Crafts','Claw Clips':'Hair Style, Aesthetic, Girly',
 'Scrunchies':'Retro, Nineties, Hair Style','Wisteria':'Flower Lover, Garden, Spring','Magnolias':'Flower Lover, Southern Garden, Spring','Zinnias':'Flower Lover, Cutting Garden, Summer'}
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
out='/home/claude/pins/mba/run/2026-12-05/'; os.makedirs(out,exist_ok=True)
for n,rows,src in (('ilA',A,'2026-12-04/ilA_cfg.json'),('ilD',D,'2026-12-04/ilD_cfg.json')):
    open(out+n+'.tsv','w').write('\n'.join('\t'.join([r['cluster'],r['shirt_text'],r['kw']]+['']*8+['']) for r in rows))
    shutil.copy('/home/claude/pins/mba/run/'+src,out+n+'_cfg.json'); json.dump(rows,open(f'/tmp/kt/il/{n}5_rows.json','w'))
    print(n,len(rows)); [print('  ',r['title'],len(r['title'])) for r in rows if len(r['title'])<32 or len(r['title'])>58]
shutil.copy('/home/claude/pins/mba/run/2026-12-04/render_upload_v5.js',out)
