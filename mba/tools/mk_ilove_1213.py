import json, re, sys, shutil, os
sys.path.insert(0,'/tmp/kt/kit'); import lean_kit as K
wdb=[l.split(' | ') for l in open('/tmp/kt/wdb.txt').read().splitlines()]
def toks(s): return [t.rstrip('s') for t in K.norm(re.sub(r'^i love (my )?','',s.lower())).split() if t not in ('cat','cats','dog','dogs')]
H={' '+' '.join(toks(x))+' ' for r in wdb for x in r[1:]}
# Kandidaten aus cand_1213.py; Marken-/Risiko-Streichungen: Harriers, Xolos, Clydesdales, Mustangs, Lynxes, Cougars, Jaguars, Eagles, Falcons, Cardinals, Kingfishers,
# Knife Making, Dyeing, Dungeons, Rubiks Cubes, Earthquakes, Zeppelins, Shakespeare (Person), Spritzes (Topseller-Dublette), Cosmopolitans, Hurricanes, Rnb, Tote Bags, Period Dramas
G={
 ('Pets','Dog Mom, Puppy Lover, Pet Owner','My'):'Bullmastiffs,Wire Fox Terriers,Australian Cattle Dogs,Foxhounds,Dalmatians,Silky Terriers,Wolfhounds,Deerhounds',
 ('Pets','Rescue Mom, Adopt Dont Shop, Pet Owner','My'):'Shelter Dogs,Shelter Cats',
 ('Pets','Working Partner, Canine Hero, Handler','My'):'Working Dogs,Therapy Dogs,Service Dogs',
 ('Pets','Cat Mom, Kitten Lover, Pet Owner','My'):'Fluffy Cats,Chonky Cats,One Eyed Cats',
 ('Pets','Pet Lover, Animal Keeper, Cute Critters','My'):'Holland Lops,Parakeets,Isopods,Tropical Fish,Guppies,Uromastyx,Kingsnakes',
 ('Pets','Horse Girl, Equestrian, Barn Life','My'):'Thoroughbreds',
 ('Pets','Farm Life, Homestead, Country Living','My'):'Farm Animals,Barnyard Animals',
 ('Explore','Wildlife Lover, Zoo Keeper, Nature Fan',''):'Chimps',
 ('Explore','Thrift Store, Second Hand, Vintage Finds',''):'Thrift Flipping,Upcycling,Furniture Restoration',
 ('Explore','Car Guy, Garage Life, Weekend Mechanic',''):'Car Restoration,Classic Cars,Muscle Cars,Vintage Trucks',
 ('Explore','Farm Life, Country Living, Rural Pride',''):'Farming,Ranching',
 ('Explore','Biker, Two Wheels, Open Road',''):'Motorcycles,Dirt Bikes,Bike Touring',
 ('Explore','Ice Sports, Team Player, Rink Life',''):'Ringette',
 ('Explore','Maker, Crafter, Handmade Life',''):'Tie Dye,Batik,Clay,Polymer Clay,Resin Art,Wire Wrapping,Metalsmithing,Silversmithing,Enameling,Glass Fusing,Lampwork,Chair Caning,Broom Making,Paper Making,Marbling',
 ('Explore','Artist, Painter, Art Studio',''):'Art Journals,Sketchbooks,Ink Drawing,Acrylic Pour,Murals,Graffiti,Street Art,Tattoos,Face Painting',
 ('Explore','Performer, Stage Life, Show Time',''):'Balloon Art,Unicycles,Circus,Clowning,Costume Making,Cosplay,Larping',
 ('Explore','History Buff, Old Times, Heritage',''):'Renaissance Faires,Medieval Fairs,Reenactment,Maypoles,Ceilidhs',
 ('Explore','Puzzle Fan, Game Night, Brain Teaser',''):'Go Game,Poker Nights,Pub Quizzes',
 ('Explore','Nature Lover, Outdoors, Earth Science',''):'The Moon,Auroras,Icebergs,Deserts,Oceans,Rivers,Moss,Fog',
 ('Explore','Science Nerd, Curious Mind, Researcher',''):'Botany,Zoology,Entomology,Ornithology,Ecology,Neuroscience,Psychology,Anthropology,Economics',
 ('Explore','Office Nerd, Numbers Person, Analyst',''):'Accounting,Spreadsheets,Data Science',
 ('Explore','Engineer, City Explorer, Transport Nerd',''):'Architecture,Skyscrapers,Subways,Aviation,Gliders,Submarines',
 ('Explore','Word Nerd, Bookworm, Language Lover',''):'Encyclopedias,Dictionaries,Etymology,Classics',
 ('Explore','Storyteller, Legends, Bookworm',''):'Mythology,Greek Myths,Norse Myths,Folklore,Fairy Tales,Ghost Stories',
 ('Food','Bakery, Fresh Bread, Carb Lover',''):'Rye Bread,Baguettes',
 ('Food','Foodie, Home Cooking, Comfort Food',''):'Korma,Chutney,Smoked Meat,Paprika,Saffron,Vanilla',
 ('Food','Veggie Lover, Garden Harvest, Farmers Market',''):'Lettuce,Salad,Cucumbers',
 ('Food','Fruit Lover, Orchard, Healthy Snack',''):'Apricots,Grapes,Cantaloupe,Blackberries,Cranberries',
 ('Food','Sweet Tooth, Candy Shop, Dessert Lover',''):'Lollipops,Butterscotch',
 ('Food','Seafood Lover, Coastal Kitchen, Fisherman',''):'Caviar,Salmon,Tuna,Sardines,Anchovies,Squid',
 ('Drinks','Soda Fan, Fizzy Drinks, Refreshing',''):'Cola,Slushies',
 ('Drinks','Wine Tasting, Cheers, Celebration',''):'Bubbly,Port',
 ('Music','Music Lover, Playlist, Live Gigs',''):'Latin Music,Electronic Music,Waltzes',
 ('Music','Dance Floor, Night Out, Party People',''):'Rave'}
DAM={'Makeup':'Beauty Lover, Glam Girl, Makeup Artist','Headbands':'Hair Accessories, Cute Style, Pretty Things','Maxi Dresses':'Summer Style, Boho Fashion, Girly',
 'Turtlenecks':'Cozy Season, Knitwear, Autumn Style','Cowboy Boots':'Country Girl, Western Style, Rodeo','Sneakers':'Sneakerhead, Street Style, Comfy Fashion',
 'Sunglasses':'Summer Style, Beach Day, Sunny Vibes','Sun Hats':'Summer Style, Beach Day, Garden Party','China Patterns':'Vintage Dishes, Tea Party, Collector',
 'Strawberry Picking':'Summer Fun, Farm Day, Berry Season','Flower Fields':'Flower Lover, Spring, Pretty Things','Bouquets':'Flower Lover, Florist, Pretty Things',
 'Dried Flowers':'Boho Decor, Florist, Cottagecore','Scented Candles':'Cozy Home, Hygge, Self Care','Affirmations':'Positive Vibes, Self Love, Mindset',
 'Manifesting':'Positive Vibes, Dream Big, Mindset','Stroller Walks':'Mom Life, Fresh Air, Baby Days'}
MY=set()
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
out='/home/claude/pins/mba/run/2026-12-13/'; os.makedirs(out,exist_ok=True)
for n,rows,src in (('ilA',A,'2026-12-09/ilA_cfg.json'),('ilD',D,'2026-12-09/ilD_cfg.json')):
    open(out+n+'.tsv','w').write('\n'.join('\t'.join([r['cluster'],r['shirt_text'],r['kw']]+['']*8+['']) for r in rows))
    shutil.copy('/home/claude/pins/mba/run/'+src,out+n+'_cfg.json'); json.dump(rows,open(f'/tmp/kt/il/{n}13_rows.json','w'))
    print(n,len(rows)); [print('  ',r['title'],len(r['title'])) for r in rows if len(r['title'])<32 or len(r['title'])>58]
