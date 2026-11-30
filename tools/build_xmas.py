import json,re,csv,datetime as dt,sys
sys.path.insert(0,'/home/claude/pinwork'); import pin_dark as PD
from PIL import Image
OUT='/home/claude/pins'; BASE='https://janjamin.github.io/pins/img/'
need=json.load(open('/home/claude/art/xmas/map.json'))
by={}
for fn,(did,t,a,b) in need.items():
    if t not in by or did.startswith('XMAS D'): by[t]=(fn,did,a)
slug=lambda s:re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')[:60]
items=sorted(by.items())
slots=['15:00','18:00','21:00','23:30','01:00','02:30','04:00']
start=dt.date(2026,12,1); rows=[]
for i,(t,(fn,did,a)) in enumerate(items):
    day=start+dt.timedelta(days=i//7); hh=slots[i%7]
    if hh<'05': day+=dt.timedelta(days=1)
    art=Image.open('/home/claude/art/xmas/'+fn); art=art.crop(art.getbbox())
    dark=did.startswith('XMAS D'); sl='xmas-'+slug(t)
    il=t.lower().startswith('i love')
    PD.make(art,'xmas' if dark else 'plain',f'{OUT}/img/{sl}.jpg','Christmas Gift Idea','funny holiday tee' if not il else 'retro i love christmas tee')
    short=re.split(r' (Funny|Christmas Winter|Family Matching|Cookie Lovers|Light Displays)',t)[0]
    title=(f'{short} Shirt – Funny Christmas Gift Idea' if len(short)<60 else short)[:100]
    kws=', '.join(dict.fromkeys([short.lower()+' shirt','funny christmas shirt','christmas gift idea','holiday party outfit','family christmas photos']))
    desc=(f'Funny "{short}" Christmas tee. Perfect for ugly sweater parties, Christmas markets, office parties, family photos and cozy holiday evenings. A fun stocking stuffer and gift for friends and family.')[:500]
    rows.append([title,BASE+sl+'.jpg','I Love Christmas T-Shirts' if il else 'Funny Christmas T-Shirts','',desc,'https://www.amazon.com/dp/'+a,f'{day}T{hh}:00',kws])
fn=f'{OUT}/batch_xmas_2026-12-01.csv'
with open(fn,'w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['Title','Media URL','Pinterest board','Thumbnail','Description','Link','Publish date','Keywords']); w.writerows(rows)
print(fn,len(rows),rows[0][6],rows[-1][6]); 
for r in rows[:6]: print(r[0],'|',r[2])
