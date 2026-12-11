import json, re, sys, shutil, os
sys.path.insert(0,'/tmp/kt/kit'); import lean_kit as K
wdb=[l.split(' | ') for l in open('/tmp/kt/wdb.txt').read().splitlines()]
def toks(s): return [t.rstrip('s') for t in K.norm(re.sub(r'^i love (my )?','',s.lower())).split() if t not in ('cat','cats','dog','dogs')]
R1=[l.split('\t')[1] for f in ('ilA','ilD') for l in open('/home/claude/pins/mba/run/2026-12-11/'+f+'.tsv').read().splitlines()]
H={' '+' '.join(toks(x))+' ' for x in R1}|{' '+' '.join(toks(x))+' ' for r in wdb for x in r[1:]}
# Runde 2 (11.12.): Food/Drinks/Music/Damen; Marken-/Risiko-Streichungen: Jaffa Cakes, Bundt Cake, Dutch Babies, Motown Music, Mary Janes, Hi NRG, Clean Girl
expl={'Foodie, Home Cooking, Comfort Food':'Croquettes,Mussels,Congee,Porridge,Acai Bowls,Bitterballen,Soda Bread',
 'Baker, Sweet Tooth, Dessert Lover':'Rhubarb Crumble,Pound Cake,Red Velvet Cake,Babka,Stroopwafels,Speculoos,Turkish Delight,Halva,Welsh Cakes,Victoria Sponge,Bakewell Tarts',
 'Tea Lover, Cozy Mornings, Afternoon Break':'Darjeeling',
 'Homemade Drinks, Farmhouse, Summer Refresher':'Switchel,Tepache',
 'Craft Beer, Brewery Tour, Pub Night':'Pilsners,Shandies',
 'Wine Tasting, Vineyard Trip, Sommelier Life':'Sherry,Riesling,Chardonnay,Lambrusco,Cava',
 'Music Lover, Indie Kid, Playlist':'Dream Pop,Trip Hop,Vaporwave,Eurodance,Highlife,Grime Music',
 'Classical Music, Concert Night, Musician':'Chamber Music',
 'Music Producer, Studio Life, Sound Engineer':'Sound Design,Audio Engineering'}
CL={k:('Music' if 'Music' in k or 'Producer' in k else ('Drinks' if any(x in k for x in ('Tea','Drinks','Beer','Wine')) else 'Food')) for k in expl}
dam={'Coastal Grandmother':'Linen Style, Beach House, Cozy Aesthetic','Bookmarks':'Bookworm, Book Club, Reader','Reading Nooks':'Bookworm, Cozy Reader, Book Club',
 'Fuzzy Slippers':'Cozy Season, Homebody, Lazy Sunday','Silk Pajamas':'Self Care, Sleepover, Cozy Nights','Nail Polish':'Nail Tech, Beauty Lover, Girly Style',
 'Charm Bracelets':'Jewelry Lover, Vintage Style, Accessory Fan','Lockets':'Vintage Jewelry, Keepsake, Romantic Style','Knit Sweaters':'Cozy Season, Knitting, Autumn Style',
 'Sundresses':'Summer Style, Vacation, Girly Fashion','Gingham':'Picnic Style, Country Chic, Vintage Pattern','Pink Bows':'Coquette Style, Girly Aesthetic, Pretty In Pink',
 'Cherry Prints':'Retro Pattern, Vintage Fashion, Rockabilly Style','Strawberry Season':'Berry Picking, Summer Fruit, Farm Life','Peach Season':'Summer Fruit, Orchard Picking, Southern Sweet',
 'Pumpkin Patches':'Fall Season, Autumn Outing, Harvest','Garden Parties':'Party Host, Summer Afternoon, Tea Party','Bachelorette Parties':'Bride Squad, Girls Weekend, Party Crew'}
it=[]
for k,s in expl.items(): it+=[dict(cluster=CL[k],shirt_text='I Love '+w,kernwort=w,kw=k) for w in s.split(',')]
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
for n,rows,src in (('ilA2',A,'2026-12-09/ilA_cfg.json'),('ilD2',D,'2026-12-09/ilD_cfg.json')):
    open(out+n+'.tsv','w').write('\n'.join('\t'.join([r['cluster'],r['shirt_text'],r['kw']]+['']*8+['']) for r in rows))
    shutil.copy('/home/claude/pins/mba/run/'+src,out+n+'_cfg.json'); json.dump(rows,open(f'/tmp/kt/il/{n}_11_rows.json','w'))
    print(n,len(rows)); [print('  ',r['title'],len(r['title'])) for r in rows if len(r['title'])<32 or len(r['title'])>58]
