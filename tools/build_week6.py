"""Woche 4.–10.1. (Kostüme für Mardi Gras/Fasching): Original-Grafiken aus archive_local (Varsity, Gym, Ruhestand, Coffee/Fuel, Dictionary, Koordinaten, Kostüme)."""
import sys,os,re,csv,glob,datetime as dt
sys.path.insert(0,'/home/claude/pinwork')
import pandas as pd, pin, pin_dark as PD
from PIL import Image
OUT='/home/claude/pins'; BASE='https://janjamin.github.io/pins/img/'; A=OUT+'/archive_local/'
d=pd.read_csv('/home/claude/pinwork/arch_lum.csv')
pinned=set()
for f in glob.glob(OUT+'/batch_*.csv'):
    for r in csv.DictReader(open(f,encoding='utf-8')): pinned.add(r['Link'].split('/dp/')[-1])
d=d[~d.asin.isin(pinned)].drop_duplicates('title')
FIT=r'(?i)gym|run|yoga|pilates|hik|swim|walk|workout|lift|cycl|bike|fitness|tennis|pickleball|climb|dance|matcha|smoothie|salad|protein|sauna|stretch|marathon|spin|row|box'
d=d.assign(_f=d.title.str.contains(FIT)).sort_values('_f',ascending=False,kind='stable')
slug=lambda s:re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')[:60]
PL={'Mom':'Moms','Dad':'Dads','Grandma':'Grandmas','Grandpa':'Grandpas','Aunt':'Aunts','Papa':'Papas','Uncle':'Uncles','Nana':'Nanas','Sister':'Sisters','Brother':'Brothers'}
US_GEO={'Anchorage','Bozeman','Chattanooga','Durham','Eugene','Fort Collins','Lancaster','Lexington','Little Rock','Missoula','Raleigh','Reno','Beaufort','St Augustine','Cape May','Galena'}
COFFEE={'Americano','Cortado','Flat White','Macchiato','Golden Milk','Mate'}
items=[]
def add(r,core,title,board,desc,kw,lab):
    items.append(dict(r=r,core=core,title=title[:100],board=board,desc=desc[:500],kw=kw,lab=lab))
for r in d.itertuples():
    t=r.title; b=r.brand
    if b=='Proud Family Varsity Co':
        m=re.match(r'^Proud (.+?) (Mom|Dad|Grandma|Grandpa|Aunt|Papa|Uncle|Nana|Sister|Brother) Varsity',t)
        if not m: continue
        h,ro=m.groups(); n=f'Proud {h} {ro}'
        add(r,n,f'{n} Shirt – Varsity Style Gift for {h} {PL[ro]}','Proud Family & Team Parent Shirts',
            f'Retro varsity style "{n}" tee with bold college letters and red stripes. Made for proud {h.lower()} {PL[ro].lower()} who cheer the loudest at every game, meet and show. A great birthday or holiday gift for the whole {h.lower()} family.',
            f'{h.lower()} {ro.lower()} shirt, proud {h.lower()} {ro.lower()}, {h.lower()} family, team parent shirt, gift for {ro.lower()}',(n,'varsity style tee'))
    elif b=='Sunset Badge Studio':
        if t.startswith('Retired'):
            job=re.match(r'Retired (.+?) Est 2027',t).group(1); n=f'Retired {job} Est 2027'
            add(r,n,f'{n} Shirt – Retirement Gift for {job}s','Retirement Gift T-Shirts',
                f'Retro sunset badge "{n}" tee – a fun retirement gift for every {job.lower()} starting the next chapter. Perfect for the retirement party, the last day at work and the first lazy morning.',
                f'retired {job.lower()} shirt, retirement gift, {job.lower()} retirement, retired 2027, retirement party',(n,'retirement gift tee'))
        else:
            n=re.split(r' (Club Member|Day Dumbbell)',t)[0]; n=n+(' Club' if 'Club Member' in t else ' Day')
            add(r,n,f'{n} Shirt – Retro Gym Badge for Lifters','Gym & Sport T-Shirts',
                f'Retro gym badge "{n}" tee for lifters, gym rats and New Year fitness goals. Perfect for arm day, leg day and every workout. A fun gift for your gym buddy.',
                f'{n.lower()} shirt, gym shirt, lifting tee, new year fitness, workout gift',(n,'retro gym tee'))
    elif b=='Quiet Words Studio':
        n=re.split(r' (Minimal|Aesthetic)',t)[0]
        gym=any(k in t for k in ['Gym','Biceps','Shoulders','Forearms','Back Muscles'])
        add(r,n,f'{n} Shirt – Minimal Funny {"Gym " if gym else ""}Humor Tee','Gym & Sport T-Shirts' if gym else 'Funny Graphic Tees',
            f'Minimal aesthetic "{n}" tee with a quiet, funny twist. {"Perfect for gym girls, workout days and New Year fitness goals." if gym else "Perfect for introverts, cozy weekends and everyday wear."} A fun gift for friends.',
            f'{n.lower()} shirt, minimal aesthetic tee, funny women shirt, {"gym girl shirt" if gym else "introvert shirt"}, gift for her',(n,'minimal aesthetic tee'))
    elif b=='Fuel Gauge Funny Sayings':
        m=re.match(r'^(Runs On|Fueled By|Powered By) (.+?) Funny Fuel Gauge',t); v,w=m.groups(); n=f'{v} {w}'
        cof=w in COFFEE
        add(r,n,f'{n} Shirt – Funny Fuel Gauge Gift for {w} Lovers','Coffee Lover T-Shirts' if cof else 'Funny Graphic Tees',
            f'Funny "{n}" tee with a retro fuel gauge on full. For everyone who cannot get through the day without {w.lower()}. A fun birthday or holiday gift for friends and coworkers.',
            f'{w.lower()} shirt, {w.lower()} lover gift, funny fuel gauge shirt, {n.lower()}, funny gift',(n,'funny fuel gauge tee'))
    elif b=='Funny Dictionary Definitions':
        w=t.split(' Definition')[0]; fam=w in {'Mom','Dad','Grandma','Wife','Husband','Sister','Brother','Auntie','Papa','Cousin'}
        add(r,w,f'{w} Definition Shirt – Funny Dictionary Gift for {"Your " if fam else ""}{w}{"" if fam else "s"}','Family Gift T-Shirts' if fam else 'Funny Job & Hobby Shirts',
            f'Funny "{w}" definition tee designed like a classic dictionary entry with pronunciation and a witty meaning. A clever birthday or holiday gift for every {w.lower()} with a sense of humor.',
            f'{w.lower()} definition shirt, funny {w.lower()} gift, dictionary shirt, {w.lower()} humor, gift idea',(f'{w} Definition','funny dictionary tee'))
    elif b=='Hometown Coordinates Studio':
        p=t.split(' Coordinates')[0]
        if p not in US_GEO: continue
        add(r,p,f'{p} Coordinates Shirt – Hometown Latitude Longitude Gift','Hometown Coordinates Shirts',
            f'Minimal "{p}" tee with GPS coordinates, latitude and longitude. Show your hometown pride, remember a favorite trip or say goodbye after a move. A great gift for locals and anyone who loves {p}.',
            f'{p.lower()} shirt, {p.lower()} coordinates, hometown shirt, {p.lower()} gift, latitude longitude tee',(p,'hometown coordinates tee'))
    elif b=='Iconic Retro I Love Designs':
        n=' '.join(t.split()[:4]) if t.split()[2]=='My' else ' '.join(t.split()[:3])
        add(r,n,f'{t} T-Shirt','I Love T-Shirts',
            f'Iconic retro "I Love" tee with a red heart – {t.lower()}. A fun gift for birthdays, holidays and every day, for men, women and kids who love it.',
            ', '.join(dict.fromkeys([n.lower()+' shirt','i love shirt','retro heart tee','gift idea','funny graphic tee'])),(n,'retro i love tee'))
    elif b=='Retro Sunset Vibes Studio':
        w=t.split(' Retro 70s')[0]; who=t.split('Vintage Sunset')[-1].strip() or w+' fans'
        add(r,w,f'{w} Shirt – Retro 70s Sunset Gift for {who}','Retro Sunset T-Shirts',
            f'Vintage 70s sunset tee with the word "{w}" under a striped retro sun. Perfect for {who.lower()}, classes, practice and weekend fun. A cool gift with throwback style.',
            f'{w.lower()} shirt, retro sunset tee, {who.lower()}, 70s vintage shirt, {w.lower()} gift',(w,'retro 70s sunset tee'))
    elif b=='Lazy Costume Club':
        an=t.split()[0]
        if 'Obviously' in t:
            ti=f'Obviously A {an} Costume Shirt – Funny Lazy Mardi Gras & Carnival Costume'; lab=(f'Obviously A {an}','funny lazy costume')
        elif 'Front View' in t:
            ti=f'{an} Front And Back Costume Shirt – Easy Funny Mardi Gras Costume'; lab=(f'{an} Costume','front and back')
        else:
            ti=f'Lazy {an} Costume Shirt – Easy Funny Mardi Gras & Carnival Costume'; lab=(f'Lazy {an} Costume','easiest costume ever')
        add(r,an,ti,'Funny Costume Shirts',
            f'Funny lazy "{an}" costume tee – the easiest costume ever. Perfect for Mardi Gras, carnival, Fasching, theme parties and spirit week. Just put it on and you are done.',
            f'lazy {an.lower()} costume, easy costume shirt, mardi gras costume, carnival costume, spirit week',lab)
import collections
g=collections.defaultdict(list)
for it in items: g[it['board']].append(it)
QUOTA={'Funny Costume Shirts':48,'I Love T-Shirts':32,'Retro Sunset T-Shirts':4,'Funny Graphic Tees':7,'Funny Job & Hobby Shirts':9}
sel={k:v[:QUOTA.get(k,0)] for k,v in g.items()}
print({k:(len(g[k]),len(v)) for k,v in sel.items()})
order=[]
while any(sel.values()):
    for k in sorted(sel,key=lambda k:-len(sel[k])):
        if sel[k]: order.append(sel[k].pop(0))
order=order[:100]
slots=['13:00','14:30','16:00','17:30','19:00','20:30','22:00','23:00','00:30','01:30','02:30','03:30','04:30','09:30','11:00']
start=dt.date(2027,1,4); rows=[]
for i,it in enumerate(order):
    day=start+dt.timedelta(days=i//15); hh=slots[i%15]
    if hh<'05': day+=dt.timedelta(days=1)
    r=it['r']; art=Image.open(A+r.file).convert('RGBA'); sl='a-'+slug(r.design_id)
    if r.brand=='Lazy Costume Club': pin.make_tinted(art,'w1' if i%2 else 'w2',f'{OUT}/img/{sl}.jpg',pin.FUR.get(it['core'],(240,240,240)))
    elif r.lum>120: PD.make(art,'plain',f'{OUT}/img/{sl}.jpg',*it['lab'])
    else: pin.make_art(art,'w1' if i%2 else 'w2',f'{OUT}/img/{sl}.jpg')
    rows.append([it['title'],BASE+sl+'.jpg',it['board'],'',it['desc'],'https://www.amazon.com/dp/'+r.asin,f'{day}T{hh}:00',it['kw']])
seen={}
for r in rows:
    k=r[0].lower()
    if k in seen:
        seen[k]+=1; r[0]=(r[0].split(' – ')[0]+f' – Design {seen[k]}')[:100]
    else: seen[k]=1
fn=f'{OUT}/batch_{start}.csv'
with open(fn,'w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['Title','Media URL','Pinterest board','Thumbnail','Description','Link','Publish date','Keywords']); w.writerows(rows)
print(fn,len(rows),rows[0][6],rows[-1][6])
