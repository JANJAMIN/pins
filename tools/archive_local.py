"""Original-T-Shirt-Grafiken aus gestageten ZIPs (MBA Exports\Designs) ins Repo pins/archive_local/ übernehmen.
Nur Designs mit US-ASIN im 90-Tage-Export. PNG, 1200 px breit, transparent. Index: archive_local/index.csv"""
import pandas as pd,glob,zipfile,os,re,sys,io,csv
from PIL import Image
U='/mnt/user-data/uploads/MBA Exports/Uploads/'; Z='/mnt/user-data/uploads/MBA Exports/Designs/'
R='/home/claude/pins/archive_local/'; os.makedirs(R,exist_ok=True)
us=pd.read_csv('/home/claude/pinwork/us_90d.csv',low_memory=False)
us['t']=us.Title.str.strip(); brand=dict(zip(us.t,us.Brand))
asins=us.groupby('t').Asin.apply(list).to_dict()
idx=R+'index.csv'; have=set()
if os.path.exists(idx): have=set(pd.read_csv(idx,dtype=str).file)
need={}
for f in glob.glob(U+'Upload_*.csv'):
    b=re.search(r'Upload_(\d{4}-\d\d-\d\d)_([0-9a-f]{8})',f); 
    if not b: continue
    d=pd.read_csv(f,dtype=str); d=d[(d.MARKETPLACE=='.com')&d['PRODUCT TYPE'].str.contains('t-shirt',case=False,na=False)]
    for _,r in d.drop_duplicates('DESIGN ID').iterrows():
        t=r['DESIGN TITLE'].strip()
        if t in asins: need[r['ARTWORK FILE NAME 1']]=(b.group(1),b.group(2),r['DESIGN ID'],t)
new=[]
for z in sorted(glob.glob(Z+'*.zip')):
    try: zf=zipfile.ZipFile(z)
    except Exception as e: print('kaputt',z,e); continue
    for n in zf.namelist():
        if n in need:
            dte,bid,did,t=need[n]; sl=re.sub(r'[^a-z0-9]+','-',did.lower()).strip('-')[:70]
            out=f'{bid}/{sl}.png'
            if out in have: continue
            im=Image.open(io.BytesIO(zf.read(n))).convert('RGBA'); bb=im.getbbox()
            if not bb: continue
            im=im.crop(bb); s=1200/max(im.size); im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
            os.makedirs(R+bid,exist_ok=True); im.save(R+out,optimize=True)
            new.append(dict(file=out,date=dte,batch=bid,design_id=did,title=t,brand=brand.get(t,''),dark=int(bool(re.search(r'(^|\s)D(\s|$)',did))),asin=asins[t][0],asins='|'.join(asins[t])))
            have.add(out)
    zf.close(); os.remove(z)
if new:
    df=pd.DataFrame(new); df.to_csv(idx,mode='a',header=not os.path.exists(idx) or os.path.getsize(idx)==0,index=False)
print('neu',len(new),'gesamt',len(have))
