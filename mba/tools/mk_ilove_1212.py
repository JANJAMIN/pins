import json, re, sys, shutil, os
sys.path.insert(0,'/tmp/kt/kit'); import lean_kit as K
wdb=[l.split(' | ') for l in open('/tmp/kt/wdb.txt').read().splitlines()]
def toks(s): return [t.rstrip('s') for t in K.norm(re.sub(r'^i love (my )?','',s.lower())).split() if t not in ('cat','cats','dog','dogs')]
H={' '+' '.join(toks(x))+' ' for r in wdb for x in r[1:]}
# Kandidaten aus cand_1212.py; Marken-/Risiko-Streichungen: Tosa Inus (Kampfhund), Doves, Rollerblading (Marke Rollerblade), Dominoes (Pizza-Marke)
G={
 ('Pets','Dog Mom, Puppy Lover, Pet Owner','My'):'Chinese Cresteds,Bolognese Dogs,Irish Terriers,Kangals,Miniature Pinschers,Blackmouth Curs,Three Legged Dogs',
 ('Pets','Cat Mom, Kitten Lover, Pet Owner','My'):'Balinese Cats,Javanese Cats,Pixiebob Cats,Kurilian Bobtails,American Bobtails,Polydactyl Cats,Khao Manee Cats',
 ('Pets','Pet Lover, Animal Keeper, Cute Critters','My'):'Fancy Rats,Parrotlets',
 ('Pets','Horse Girl, Equestrian, Barn Life','My'):'Appaloosas',
 ('Explore','Beach Day, Coastal Life, Seaside Fun',''):'Crabbing,Clamming',
 ('Explore','Outdoor Adventure, Thrill Seeker, Explorer',''):'Canyoneering,Ziplining,Tobogganing',
 ('Explore','Track And Field, Athlete, Sports Fan',''):'Pole Vaulting,Obstacle Races,Foam Rolling',
 ('Explore','Maker, Crafter, Handmade Life',''):'Rug Hooking,Tatting,Bobbin Lace,Wheel Throwing,Leatherwork,Paper Quilling,Screen Printing',
 ('Explore','Artist, Painter, Art Studio',''):'Gouache,Life Drawing,Doodling,Diamond Painting',
 ('Explore','Puzzle Fan, Game Night, Brain Teaser',''):'Word Searches',
 ('Explore','Model Maker, Hobby Room, Miniature Fan',''):'Model Railways,Dollhouses',
 ('Explore','Science Nerd, Curious Mind, Explorer',''):'Geology,Paleontology,Archaeology,Physics,Chemistry,Biology,Statistics',
 ('Explore','History Buff, Old Times, Heritage',''):'History,Family History,Cartography,Trams,Windmills,Castles,Ruins,Museums,Typewriters',
 ('Explore','Word Nerd, Bookworm, Language Lover',''):'Linguistics,Grammar,Philosophy,Haiku,Short Stories',
 ('Explore','Snail Mail, Pen Friend, Stationery Lover',''):'Penpals,Postcards',
 ('Explore','Teacher Life, Educator, School Staff',''):'Teaching',
 ('Explore','Nurse Life, Healthcare Hero, Hospital Staff',''):'Nursing',
 ('Food','Home Cook, Preserving, Farmhouse Kitchen',''):'Pickling',
 ('Food','Fruit Lover, Tropical, Healthy Snack',''):'Persimmons,Lychees,Dragon Fruit,Passion Fruit,Papayas,Kumquats,Yuzu,Guavas,Jackfruit,Starfruit',
 ('Food','Berry Picking, Orchard, Garden Harvest',''):'Quince,Gooseberries,Elderberries,Huckleberries,Mulberries,Lingonberries',
 ('Food','Veggie Lover, Garden Harvest, Farmers Market',''):'Cauliflower,Parsnips,Beets,Radishes,Artichokes,Asparagus,Zucchini,Bok Choy,Chickpeas',
 ('Food','Nut Lover, Healthy Snack, Trail Mix',''):'Pistachios,Cashews,Walnuts,Hazelnuts,Almonds',
 ('Food','Foodie, Home Cooking, Comfort Food',''):'Ranch Dressing,Rice Pudding,Bread Pudding,Quinoa,Ricotta,Pelmeni',
 ('Food','British Cuisine, Teatime, Comfort Food',''):'Eton Mess,Welsh Rarebit,Bara Brith,Colcannon,Kedgeree,Cranachan',
 ('Drinks','Cocktail Hour, Home Bar, Digestif',''):'Sambuca,Absinthe,Calvados,Armagnac',
 ('Drinks','Wine Tasting, Vineyard Trip, Sommelier Life',''):'Grenache',
 ('Drinks','Healthy Drinks, Juice Bar, Fresh Start',''):'Kvass,Cold Pressed Juice',
 ('Music','Music Lover, Playlist, Live Gigs',''):'Americana,Cajun Music,New Romantic,Soundtracks',
 ('Music','Musician, Band Practice, Rhythm',''):'Percussion,DJing'}
DAM={'Fresh Flowers':'Flower Lover, Florist, Pretty Things','Hair Braiding':'Hair Stylist, Salon Life, Braid Lover','Gold Jewelry':'Jewelry Lover, Accessory Fan, Glam Style',
 'Hoop Earrings':'Jewelry Lover, Accessory Fan, Statement Style','Cardigans':'Cozy Season, Knitwear, Autumn Style','Linen':'Summer Style, Coastal Aesthetic, Easy Living',
 'Florals':'Spring Style, Flower Lover, Pretty Pattern','Leopard Print':'Wild Style, Fashion Lover, Bold Pattern','Hosting':'Party Host, Dinner Guests, Home Entertainer',
 'Dinner Parties':'Party Host, Home Cook, Friends Night','Tablescapes':'Party Host, Table Decor, Home Entertainer','Interior Design':'Designer, Home Styling, Decor Lover',
 'Home Decor':'Interior Lover, Cozy Living, Styling','Organizing':'Neat Freak, Tidy Home, Clean Living','Label Makers':'Neat Freak, Tidy Home, Organized Life',
 'Planners':'Planner Girl, Organized Life, Stationery Lover','Notebooks':'Journaling, Stationery Lover, Writer','Gel Pens':'Stationery Lover, Journaling, Doodler',
 'Highlighters':'Study Life, Student, Stationery Lover','Wedding Planning':'Bride To Be, Engaged, Wedding Season','Nieces':'Proud Aunt, Uncle Life, Family Love',
 'Nephews':'Proud Aunt, Uncle Life, Family Love','Best Friends':'Bestie, Friendship, Girls Trip'}
MY={'Nieces','Nephews','Best Friends'}
it=[]
for (cl,kw,my),s in G.items():
    for w in s.split(','): it.append(dict(cluster=cl,shirt_text=('I Love My ' if my else 'I Love ')+w,kernwort=w,kw=kw))
itD=[dict(cluster='Damen',shirt_text=('I Love My ' if w in MY else 'I Love ')+w,kernwort=w,kw=k) for w,k in DAM.items()]
def title(a,k):
    t=a
    for ph in [p.strip().title() for p in k.split(',')]:
        if len(t+' '+ph)<=60: t=t+' '+ph
        else: break
    return t
seen=set()
def build(items):
    rows=[]
    for x in items:
        t0=' '+' '.join(toks(x['kernwort']))+' '
        if any((t0 in h or h in t0) and len(h.strip())>2 for h in H) or t0 in seen: print('DUP',x['kernwort']); continue
        seen.add(t0)
        k=x['kw']; t=title(x['shirt_text'],k); ws=re.findall(r'[a-z0-9]+',t.lower())
        dup=[w for w in set(ws) if ws.count(w)>1 and len(w)>2]
        if dup: k=', '.join(p for p in k.split(', ') if not set(re.findall(r'[a-z]+',p.lower()))&set(dup)); t=title(x['shirt_text'],k)
        ws=re.findall(r'[a-z0-9]+',t.lower()); assert not [w for w in set(ws) if ws.count(w)>1 and len(w)>2], t
        assert not re.search(r'gift|geschenk|cadeau|regalo|shirt|hoodie|\btee\b',t+k,re.I), t
        rows.append(x|{'kw':k,'title':t})
    return rows
A=build(it); D=build(itD)
out='/home/claude/pins/mba/run/2026-12-12/'; os.makedirs(out,exist_ok=True)
for n,rows,src in (('ilA',A,'2026-12-09/ilA_cfg.json'),('ilD',D,'2026-12-09/ilD_cfg.json')):
    open(out+n+'.tsv','w').write('\n'.join('\t'.join([r['cluster'],r['shirt_text'],r['kw']]+['']*8+['']) for r in rows))
    shutil.copy('/home/claude/pins/mba/run/'+src,out+n+'_cfg.json'); json.dump(rows,open(f'/tmp/kt/il/{n}12_rows.json','w'))
    print(n,len(rows)); [print('  ',r['title'],len(r['title'])) for r in rows if len(r['title'])<32 or len(r['title'])>58]
