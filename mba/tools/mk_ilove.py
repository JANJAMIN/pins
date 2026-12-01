import json, re, copy
V=json.load(open('vorrat.json')); C=json.load(open('mba_cfg.json')); B=json.load(open('/tmp/kt/kit/browser_cfg.json'))
sel=V[50:110]
KW={'Drinks':'Drink Lover, Happy Hour, Bar Night',
 'Dogs':'Dog Mom, Puppy Lover, Pet Owner','Cats':'Kitty Mom, Feline Lover, Cat Lady',
 'Farm':'Farm Life, Barn Animals, Farmer','Small':'Pet Mom, Pet Owner, Animal Lover',
 'Damen':'Women, Girls, Aesthetic','Fitness':'Gym Humor, Workout, Fitness Girl'}
OV={'I Love Hot Chocolate':'Cocoa, Winter, Cozy','I Love Chai Latte':'Coffee Shop, Tea Lover, Cozy','I Love Sparkling Water':'Bubbly, Hydration, Seltzer Fan',
 'I Love IPA':'Craft Beer, Brewery, Hops','I Love Martinis':'Cocktail Hour, Bartender, Classy','I Love Gin And Tonic':'Cocktail Hour, Bartender, Summer','I Love Rum Punch':'Cocktail, Tiki Bar, Beach Party',
 'I Love Cows':'Farm Life, Farmer, Barn','I Love Pigs':'Farm Life, Farmer, Barn','I Love Sheep':'Farm Life, Farmer, Wool',
 'I Love My Leopard Geckos':'Reptile Owner, Gecko Mom, Lizard','I Love Turtles':'Animal Lover, Ocean, Reptile','I Love Goldfish':'Aquarium, Fish Keeper, Pet Owner',
 'I Love My Bunnies':'Rabbit Mom, Easter, Pet Owner','I Love My Hamsters':'Pet Owner, Kids, Rodent Fan','I Love My Ponies':'Horse Girl, Equestrian, Riding',
 'I Love Brunch Dates':'Weekend, Mimosas, Besties','I Love Coffee Shops':'Barista, Latte, Cafe Girl','I Love Flower Shops':'Florist, Plant Mom, Bouquet',
 'I Love Self Care':'Spa Day, Wellness, Pamper','I Love Face Masks':'Skincare, Spa Day, Beauty','I Love Lip Gloss':'Makeup, Beauty, Girly',
 'I Love Pink Things':'Girly, Pastel, Cute','I Love Sparkles':'Glitter, Girly, Party','I Love Cozy Socks':'Winter, Hygge, Homebody',
 'I Love Big Sweaters':'Autumn, Hygge, Cozy Season','I Love Fuzzy Blankets':'Hygge, Homebody, Winter','I Love Fall Candles':'Autumn, Hygge, Cozy Season',
 'I Love Hot Girl Walks':'Walking, Fitness, Women','I Love Matcha Lattes':'Green Tea, Cafe Girl, Barista','I Love Rom Coms':'Movie Night, Romance, Besties',
 'I Love True Crime':'Podcast, Mystery, Detective','I Love Reality TV':'Binge Watching, Couch, Besties','I Love Murder Mysteries':'Detective, Crime Novels, Bookworm',
 'I Love Fantasy Books':'Bookworm, Reader, Bookish','I Love Thriller Books':'Bookworm, Reader, Suspense','I Love Poetry Books':'Bookworm, Reader, Poet',
 'I Love Broadway':'Theater, Musicals, Show Tunes','I Love Country Music':'Cowgirl, Line Dance, Nashville','I Love Pop Music':'Concert, Singer, Dance',
 'I Love Eighties Music':'Retro, 80s, Synthpop','I Love Nineties Music':'Retro, 90s, Throwback','I Love Emo Music':'Punk, Concert, Alternative','I Love Punk Rock':'Concert, Alternative, Band',
 'I Love Triceps':'Gym Humor, Workout, Arm Day','I Love Abs':'Gym Humor, Workout, Core','I Love Glutes':'Gym Humor, Workout, Leg Day','I Love Quads':'Gym Humor, Workout, Leg Day','I Love Dimples':'Cute, Smile, Girlfriend'}
CATS={'Siamese Cats','Rescue Cats'}
def kw(x):
    a=x['shirt_text']
    if a in OV: return OV[a]
    if x['cluster']=='Pets': return KW['Cats'] if x['kernwort'] in CATS else KW['Dogs']
    return KW[x['cluster']]
def title(a,k):
    t=a
    for ph in [p.strip().title() for p in k.split(',')]:
        if len(t+' '+ph)<=60: t=t+' '+ph
        else: break
    return t
rows=[]
for x in sel:
    a=x['shirt_text']; k=kw(x); t=title(a,k); ws=re.findall(r'[a-z0-9]+',t.lower())
    dup=[w for w in set(ws) if ws.count(w)>1 and len(w)>2]
    assert not dup,(t,dup)
    rows.append(x|{'kw':k,'title':t})
TX={'default':["Retro {a} design with bold vintage lettering and a red heart. A fun statement for men, women and teens who love {w}.",
  "Clean, iconic typography in the classic I love style. Great for {k}, birthdays, holidays and everyday style.",
  "{a} - iconic retro I love design with a red heart and bold vintage lettering. For everyone who proudly shows their love for {w}."],
 'Pets':["Retro {a} design with bold vintage lettering and a red heart. Cute statement for proud owners and fans of {w}.",
  "Iconic typography in the classic I love style for animal lovers, families and friends. Great for {k}, birthdays and holidays.",
  "{a} - iconic retro I love design with a red heart and bold vintage lettering. For every proud owner and fan of {w}."],
 'Drinks':["Retro {a} design with bold vintage lettering and a red heart. Funny drinking statement for men and women who love {w}.",
  "Iconic typography in the classic I love style for parties, bar nights and weekends. Great for {k}, birthdays and holidays.",
  "{a} - iconic retro I love design with a red heart and bold vintage lettering. For everyone who enjoys {w} with friends."],
 'Damen':["Retro {a} design with bold vintage lettering and a red heart. Cute aesthetic statement for women and girls who love {w}.",
  "Iconic typography in the classic I love style for besties, sisters and girlfriends. Great for {k}, birthdays and holidays.",
  "{a} - iconic retro I love design with a red heart and bold vintage lettering. For every woman and girl who loves {w}."],
 'Fitness':["Retro {a} design with bold vintage lettering and a red heart. Funny gym statement for women and men who love {w}.",
  "Iconic typography in the classic I love style for gym girls, lifters and workout buddies. Great for {k} and training days.",
  "{a} - funny iconic retro I love design with a red heart and bold vintage lettering. For gym lovers and everyone who loves {w}."]}
BAN=['shirt','tee ','hoodie','gift','apparel','outfit','mug']
for v in TX.values():
    for s in v: assert not any(b in s.lower() for b in BAN), s
def mkcfg(damen):
    c=copy.deepcopy(C); c['markets']={'.com':'en','.co.uk':'en'}; c['desc_pad']='Retro vintage I love design with a red heart.'
    c['title_tpl']={'en':'{a}'}; c['text_tpl']={'en|'+k:v for k,v in TX.items()}
    keep=['Standard t-shirt','Premium t-shirt','Comfort colors heavyweight t-shirt','Tank top','Long sleeve t-shirt','Raglan','Sweatshirt','Pullover hoodie','Zip hoodie']
    if damen: keep+=['V-neck t-shirt','Crop top','Comfort colors crop sweatshirt']
    c['products']=[{'product':p['product'],'art':p['art'],'location':'Front','fits':p['fits'],'colors':p['colors_light'],'price':p['price'],'markets':[m for m in p['markets'] if m in ('.com','.co.uk')]} for p in B['products'] if p['product'] in keep]
    c['text_color']='#000000'; c['heart_color']='#BF3736'
    return c
A=[r for r in rows if r['cluster']!='Damen']; D=[r for r in rows if r['cluster']=='Damen']
def tsv(rs): return '\n'.join('\t'.join([r['cluster'],r['shirt_text'],r['kw']]+['']*8+['']) for r in rs)
out='/home/claude/pins/mba/run/2026-12-01/'
for n,rs,dm in (('ilA',A,False),('ilD',D,True)):
    open(out+n+'.tsv','w').write(tsv(rs)); json.dump(mkcfg(dm),open(out+n+'_cfg.json','w'),ensure_ascii=False)
    print(n,len(rs)); [print('  ',r['title'],len(r['title'])) for r in rs[:4]]
json.dump(rows,open('/tmp/kt/il/rows_sel.json','w'))
