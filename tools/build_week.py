"""Wochen-Batch: neue Gewinner (Sales-Report US), frische Varianten für Pinterest-Gewinner, Rest aus Okt-Export."""
import sys,os,re,csv,datetime as dt
sys.path.insert(0,'/home/claude/pinwork')
import pandas as pd, build_batch as B, pin
OUT='/home/claude/pins'; BASE='https://janjamin.github.io/pins/img/'
done=set(os.path.splitext(f)[0] for f in os.listdir(OUT+'/img'))
slug=lambda a:re.sub(r'[^a-z0-9]+','-',a.lower().replace('&','n').replace('ä','ae').replace('ö','oe').replace('ü','ue')).strip('-')
# zusätzliche Kategorien
B.put('music','Techno|Band|Elevator Music'); B.put('drinks','Tequila|Hot Toddy|Aquavit|Wassail')
B.put('food','Pasta Salad|Penne|Milk And Honey'); B.put('fitness','Shoulders|Hamstrings'); B.put('animals','Water Rats')
B.PEOPLE.update({'Middle Child':'middle children and siblings','Property Manager':'property managers and landlords'})
for k in ['Middle Child','Property Manager']: B.C[k]='people'
B.NAMES+= ['Michelle']
FIX={'I Love Aquavit Scandinavian Spirits Nordic Drinks Schnapps':'I Love Aquavit','I Love Elevator Music Easy Listening Smooth Jazz':'I Love Elevator Music',
     'I Love Hamstrings Leg Workout Deadlift Fans Bodybuilders':'I Love Hamstrings','I Love Wassail Winter Festivities Mulled Cider Carol Singers':'I Love Wassail'}
BLOCK=B.BLOCK|{'Jell-o','Jell-O Shots','Munchkin','Motown','Spam','Crossfit','Tupperware Collection','White New Balance Sneakers','Monk','Politics'}
class R:  # Zeile
    def __init__(s,art,asin,student=False): s.art=art; s.Asin=asin; s.w=B.word(art); s.student=student; s.cat=B.cat(s)
# 1) neue Verkäufer November (US)
s=pd.read_csv('/mnt/user-data/uploads/MBA Exports/SALES_REPORT-11_1_26-11_27_26.csv')
s=s[(s.Mkt=='.com')&s.Title.str.match(r'(?i)^i love')&~s.Title.str.contains('Retro Heart')&~s.Title.str.contains('First Name Matching')]
s['pt']=(s['Product Type']!='Standard t-shirt').astype(int); s=s.sort_values('pt')
new=[];seen=set()
for t,a in zip(s.Title,s.ASIN):
    art=FIX.get(t,re.sub(B.SUF,'',t)); r=R(art,a,'Student Major' in t)
    if art in seen or r.w in BLOCK or slug(art) in done: continue
    seen.add(art); new.append(r)
# 2) Varianten für Gewinner
raw=pd.read_csv(B.SRC); raw=raw[raw.Marketplace=='US']; raw['art']=raw.Title.str.replace(B.SUF,'',regex=True)
asin_of=lambda art:(raw[raw.art==art].Asin.tolist() or [None])[0]
WIN=['I Love Winter','I Love Biceps','I Love My Marine','I Love My Luc','I Love Fila Brasileiro','I Love Spaghetti','I Love R&B','I Love Earth',
     'I Love Running','I Love Mashed Potatoes','I Love Ginger Ale','I Love Dubstep','I Love Water','I Love Gas Station Snacks','I Love Music','I Love Yellow-bellied Slider Turtle']
SALES_ASIN=dict(zip(s.Title.str.replace(B.SUF,'',regex=True),s.ASIN))
var=[R(a,asin_of(a) or SALES_ASIN.get(a) or 'B0H7PS1PSY' if a=='I Love My Marine' else asin_of(a) or SALES_ASIN.get(a)) for a in WIN]
var=[r for r in var if r.Asin]
SUB={'music':'for music lovers','food':'for foodies','drinks':'for drink lovers','fitness':'for gym lovers','animals':'for animal lovers',
     'people':'for proud families','student':'for students','names':'for couples','funny':'with a retro twist'}
SUBX={'Winter':'for snow & winter lovers','Earth':'for nature lovers','Marine':'for Marine families','Gas Station Snacks':'for snack lovers','Water':'for water drinkers'}
# 3) Rest aus Okt-Export
rest=[r for r in B.d.itertuples() if slug(r.art) not in done and r.art not in seen]
N=int(sys.argv[1]) if len(sys.argv)>1 else 100
items=[('new',r) for r in new]+[('var',r) for r in var]+[('rest',r) for r in rest]
# mischen: new/var/rest abwechselnd, damit jeder Tag gemischt ist
q={k:[x for x in items if x[0]==k] for k in ['new','var','rest']}; order=[]
while any(q.values()):
    for k in ['new','rest','var','new','rest']:
        if q[k]: order.append(q[k].pop(0))
order=order[:N]
slots=['13:00','14:30','16:00','17:30','19:00','20:30','22:00','23:00','00:30','01:30','02:30','03:30','04:30','11:00']
start=dt.date(2026,11,30); rows=[]
for i,(kind,r) in enumerate(order):
    day=start+dt.timedelta(days=i//14); hh=slots[i%14]
    if hh<'05': day+=dt.timedelta(days=1)
    t,ds,kw=B.texts(r); sl=slug(r.art); m='w1' if i%2 else 'w2'
    if kind=='var':
        sl+='-v2'; pin.make_variant(r.art,m,f'{OUT}/img/{sl}.jpg','Christmas Gift Idea',SUBX.get(r.w,SUB[r.cat]))
        t=(f'{r.art} T-Shirt – Christmas Gift Idea {SUBX.get(r.w,SUB[r.cat]).title()}')[:100]
        ds=(ds.split('.')[0]+'. Looking for a Christmas gift? This retro tee makes a fun stocking stuffer and holiday present for friends, family and coworkers.')[:500]
    else: pin.make(r.art,m,f'{OUT}/img/{sl}.jpg')
    rows.append([t,BASE+sl+'.jpg',B.BOARD[r.cat],'',ds,'https://www.amazon.com/dp/'+r.Asin,f'{day}T{hh}:00',kw])
fn=f'{OUT}/batch_{start}.csv'
with open(fn,'w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['Title','Media URL','Pinterest board','Thumbnail','Description','Link','Publish date','Keywords']); w.writerows(rows)
print(fn,len(rows),rows[0][6],rows[-1][6]); print({k:sum(1 for x in order if x[0]==k) for k in ['new','var','rest']})
print('neu:',[r.art for r in new])
