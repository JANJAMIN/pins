"""Woche 7.–13.12.: dunkle Familien-Designs (Varsity/Sunset/Fuel/Tinsel) + Weihnachts-Varianten der hellen I-Love-Designs."""
import sys,os,re,csv,datetime as dt
sys.path.insert(0,'/home/claude/pinwork')
import pandas as pd, build_batch as B, pin, pin_dark as PD, families as FM
from PIL import Image
OUT='/home/claude/pins'; BASE='https://janjamin.github.io/pins/img/'
slug=lambda a:re.sub(r'[^a-z0-9]+','-',a.lower().replace('&','n')).strip('-')
s=pd.read_csv('/mnt/user-data/uploads/MBA Exports/SALES_REPORT-11_1_26-11_27_26.csv'); s=s[s.Mkt=='.com']
PL={'Mom':'moms','Dad':'dads','Grandma':'grandmas','Grandpa':'grandpas','Aunt':'aunts','Papa':'papas','Uncle':'uncles'}
def occ(h):
    h=h.lower()
    return {'theater':'opening night and every show','dance':'competitions and recitals','cheer':'competitions and game day',
            'esports':'tournaments and gaming nights','wrestling':'meets and tournaments'}.get(h,'game day and every match')
dark=[];seen=set()
for t,a in zip(s.Title,s.ASIN):
    m=re.match(r'^Proud (.+) (\w+) Varsity Style',t); 
    if m:
        h,r=m.group(1),m.group(2); key=('v',h,r)
        if key in seen: continue
        seen.add(key); n=f'Proud {h} {r}'
        dark.append(dict(key=n,art=FM.render('varsity',('',h,r)),asin=a,board='Proud Family & Team Parent Shirts',
          title=f'{n} Shirt – Varsity Style Gift for {h} {PL.get(r,r.lower()+"s").title()}',
          desc=f'Retro varsity style "{n}" tee with bold college letters and red stripes. Made for {h.lower()} {PL.get(r,"fans")} who cheer the loudest at {occ(h)}. A great Christmas or birthday gift for the whole {h.lower()} family.',
          kw=f'{h.lower()} {r.lower()} shirt, proud {h.lower()} {r.lower()}, {h.lower()} family, team parent shirt, gift for {r.lower()}',
          lab=(n,'varsity style tee'),lab2=('Christmas Gift Idea',f'for proud {h.lower()} {PL.get(r,"fans")}')))
        continue
    m=re.match(r'^(\w+) Retro 70s Vintage Sunset',t)
    if m:
        w=m.group(1)
        if ('s',w) in seen: continue
        seen.add(('s',w)); who={'Dodgeball':'dodgeball players','Tango':'tango dancers','Kizomba':'kizomba dancers'}.get(w,w.lower()+' fans')
        dark.append(dict(key=w+' sunset',art=FM.render('sunset',(w,)),asin=a,board='Retro Sunset T-Shirts',
          title=f'{w} Shirt – Retro 70s Sunset Gift for {who.title()}',
          desc=f'Vintage 70s sunset tee with the word "{w}" under a striped retro sun. Perfect for {who}, classes, practice and weekend parties. A cool Christmas or birthday gift with throwback style.',
          kw=f'{w.lower()} shirt, retro sunset tee, {who}, 70s vintage shirt, gift for {who.split()[0]}',
          lab=(f'{w} Lovers','retro 70s sunset tee'),lab2=('Christmas Gift Idea','for '+who)))
        continue
    m=re.match(r'^(Runs On|Fueled By|Powered By) (.+?) Funny Fuel Gauge',t)
    if m:
        v,w=m.group(1),m.group(2)
        if ('f',w) in seen: continue
        seen.add(('f',w))
        dark.append(dict(key=f'{v} {w}',art=FM.render('fuel',(v,w)),asin=a,board='Drinks & Cocktail T-Shirts',
          title=f'{v} {w} Shirt – Funny Fuel Gauge Gift for {w} Lovers',
          desc=f'Funny "{v} {w}" tee with a retro fuel gauge on full. For everyone who cannot get through the day without {w.lower()}. A fun Christmas or birthday gift for friends and coworkers.',
          kw=f'{w.lower()} shirt, {w.lower()} lover gift, funny fuel gauge shirt, {v.lower()} {w.lower()}, funny drink shirt',
          lab=(f'{v} {w}','funny fuel gauge tee'),lab2=('Christmas Gift Idea',f'for {w.lower()} lovers')))
tin=Image.open('/home/claude/art/tinsel.png')
dark.append(dict(key='Official Tinsel Inspector',art=tin,asin='B0HQWVQY6R',board='Funny Christmas T-Shirts',
  title='Official Tinsel Inspector Shirt – Funny Christmas Tree Decorating Tee',
  desc='Funny "Official Tinsel Inspector" Christmas tee with a gold star and snowflakes. Perfect for tree decorating day, ugly sweater parties, family Christmas photos and holiday office parties. A fun gift for the person who always fixes the tinsel.',
  kw='funny christmas shirt, tinsel inspector, christmas tree decorating, holiday party shirt, family christmas',
  lab=('Official Tinsel Inspector','funny christmas tee'),lab2=('Christmas Party Idea','for tree decorating fans')))
# helle Weihnachts-Varianten
done=set(os.path.splitext(f)[0] for f in os.listdir(OUT+'/img'))
raw=B.d.sort_values('Sold (All time)',ascending=False)
light=[r for r in raw.itertuples() if slug(r.art)+'-v2' not in done and r.cat!='names']
names=[r for r in raw.itertuples() if r.cat=='names']  # Namen → Valentinstag, nicht jetzt
SUB={'music':'for music lovers','food':'for foodies','drinks':'for drink lovers','fitness':'for gym lovers','animals':'for animal lovers',
     'people':'for proud families','student':'for students','funny':'with a retro twist'}
items=[('d1',x) for x in dark]+[('d2',x) for x in dark]
N=100; nl=N-len(items); items+=[('l',r) for r in light[:nl]]
# mischen
q={'d':[i for i in items if i[0]!='l'],'l':[i for i in items if i[0]=='l']}; order=[]
while q['d'] or q['l']:
    if q['d']: order.append(q['d'].pop(0))
    for _ in range(2):
        if q['l']: order.append(q['l'].pop(0))
slots=['13:00','14:30','16:00','17:30','19:00','20:30','22:00','23:00','00:30','01:30','02:30','03:30','04:30','11:00']
start=dt.date(2026,12,7); rows=[]
for i,(k,x) in enumerate(order):
    day=start+dt.timedelta(days=i//14); hh=slots[i%14]
    if hh<'05': day+=dt.timedelta(days=1)
    if k=='l':
        r=x; sl=slug(r.art)+'-v2'; sub=SUB[r.cat]
        pin.make_variant(r.art,'w1' if i%2 else 'w2',f'{OUT}/img/{sl}.jpg','Christmas Gift Idea',sub)
        t,ds,kw=B.texts(r)
        t=f'{r.art} T-Shirt – Christmas Gift Idea {sub.title()}'[:100]
        ds=(ds.split('.')[0]+'. Looking for a Christmas gift? This retro tee makes a fun stocking stuffer and holiday present for friends, family and coworkers.')[:500]
        rows.append([t,BASE+sl+'.jpg',B.BOARD[r.cat],'',ds,'https://www.amazon.com/dp/'+r.Asin,f'{day}T{hh}:00',kw])
    else:
        sl=slug(x['key'])+('-xmas' if k=='d2' else '-dark')
        if k=='d1': PD.make(x['art'],'plain',f'{OUT}/img/{sl}.jpg',*x['lab']); t=x['title']; ds=x['desc']
        else:
            PD.make(x['art'],'xmas',f'{OUT}/img/{sl}.jpg',*x['lab2'])
            t=(x['title'].split(' – ')[0]+' – Christmas Gift Idea')[:100]; ds=x['desc']
        rows.append([t[:100],BASE+sl+'.jpg',x['board'],'',ds[:500],'https://www.amazon.com/dp/'+x['asin'],f'{day}T{hh}:00',x['kw']])
fn=f'{OUT}/batch_{start}.csv'
with open(fn,'w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['Title','Media URL','Pinterest board','Thumbnail','Description','Link','Publish date','Keywords']); w.writerows(rows)
print(fn,len(rows),rows[0][6],rows[-1][6],'dark',len(dark),'light',len([o for o in order if o[0]=='l']),'light übrig',len(light)-nl,'names',len(names))
print([d['key'] for d in dark])
