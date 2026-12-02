import json, re, sys
sys.path.insert(0,'/tmp/kt/kit'); import lean_kit as K
V=json.load(open('/tmp/kt/il/vorrat.json')); sel=V[110:170]
wdb=[l.split(' | ') for l in open('/tmp/kt/wdb.txt').read().splitlines()]
have={K.norm(re.sub(r'^i love (my )?','',x.lower())).rstrip('s') for r in wdb for x in r}
src='/home/claude/pins/mba/run/2026-12-01/'
A=json.load(open(src+'ilA_cfg.json')); D=json.load(open(src+'ilD_cfg.json'))
CATS={'Ragdolls','Bengal Cats','Sphynx Cats','Persian Cats','British Shorthairs','Scottish Folds','Norwegian Forest Cats','Tortie Cats','Gray Cats','White Cats'}
BIRDS={'Lovebirds','Canaries','Finches','Pigeons','Quail','Turkeys'}
OV={'I Love Freckles':'Cute, Redhead, Natural Beauty','I Love Curly Hair':'Ringlets, Natural Beauty, Women','I Love Tall Men':'Girlfriend, Wife, Funny Women',
 'I Love Strong Women':'Girl Power, Empowered, Gym Life','I Love Protein Shakes':'Gym Humor, Workout, Fitness Girl',
 'I Love My Quail':'Backyard Farm, Homestead, Bird Owner','I Love My Turkeys':'Backyard Farm, Homestead, Farmer'}
def kw(x):
    a=x['shirt_text']
    if a in OV: return OV[a]
    k=x['kernwort']
    if k in CATS: return 'Kitty Mom, Feline Lover, Cat Lady'
    if k in BIRDS: return 'Bird Mom, Parrot Owner, Aviary'
    return 'Dog Mom, Puppy Lover, Pet Owner'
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
    a=x['shirt_text']; k=kw(x); t=title(a,k); ws=re.findall(r'[a-z0-9]+',t.lower())
    dup=[w for w in set(ws) if ws.count(w)>1 and len(w)>2]; assert not dup,(t,dup)
    assert not re.search(r'gift|shirt|hoodie|\btee\b',t+k,re.I)
    rows.append(x|{'kw':k,'title':t})
print('skip',skip)
def tsv(rs): return '\n'.join('\t'.join([r['cluster'],r['shirt_text'],r['kw']]+['']*8+['']) for r in rs)
out='/home/claude/pins/mba/run/2026-12-02/'
Ar=[r for r in rows if r['cluster']!='Fitness']; Dr=[r for r in rows if r['cluster']=='Fitness']
for n,rs,c in (('ilA',Ar,A),('ilD',Dr,D)):
    open(out+n+'.tsv','w').write(tsv(rs)); json.dump(c,open(out+n+'_cfg.json','w'),ensure_ascii=False)
    print(n,len(rs)); [print('  ',r['title'],len(r['title'])) for r in rs[:3]]
json.dump(rows,open('/tmp/kt/il/rows_sel.json','w'))
