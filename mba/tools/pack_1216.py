# 16.12.: Tagespaket (+ Gemini gem16, Sprach-I-Love DE/IT/FR/ES, Lean-Streichliste) bauen: eine CSV + ZIP(s) < 90 MB + Vorschau-JPGs
import csv, io, os, shutil, zipfile, sys
from PIL import Image
D='2026-12-16'; NAME=sys.argv[1]; O='/tmp/kt/out/'; UP=f'/home/claude/pins/mba/upload/{D}/'; AR=f'/home/claude/pins/archive/{D}/'
os.makedirs(UP,exist_ok=True); os.makedirs(AR,exist_ok=True)
sets=[('ilA',O+'ilA',''),('ilAD',O+'ilAD',' D'),('ilDE',O+'ilDE',' DE'),('ilDED',O+'ilDED',' DE D'),('ilIT',O+'ilIT',' IT'),('ilITD',O+'ilITD',' IT D'),
      ('ilFR',O+'ilFR',' FR'),('ilFRD',O+'ilFRD',' FR D'),('ilES',O+'ilES',' ES'),('ilESD',O+'ilESD',' ES D'),('L16',O+'L16/png',''),('gem','/tmp/kt/gem16/out','')]
DROP={'MIN GymRestDayRomantic H','MIN GymSoreToday H','MIN GymProteinEra H','MIN GymPilatesPrincess H'}  # Tageslimit 4800
head=None; rows=[]; files={}; ids=set(); designs={}
for n,pd,suf in sets:
    src={'L16':O+'L16/upload.csv','gem':'/tmp/kt/gem16/gem.csv'}.get(n,O+n+'.csv')
    R=list(csv.reader(io.open(src,encoding='utf-8-sig',newline='')))
    if head is None: head=R[0]
    assert R[0]==head,(n,R[0])
    ren={}
    for r in R[1:]:
        if r[0] in DROP: continue
        old=r[0]; new=old+suf; r[0]=new
        for c in (4,6):
            if r[c]:
                nf=r[c][:-4].replace(old,new,1)+'.png' if suf else r[c]; ren[r[c]]=nf; r[c]=nf
        designs[new]=n; rows.append(r)
    for f,nf in ren.items():
        assert nf not in files,('Dateikollision',nf); files[nf]=os.path.join(pd,f)
assert len(designs)==len(set(designs))
for nf,p in files.items(): assert os.path.exists(p),p
fn=f'{D}_{NAME}_{len(designs)}D'
with io.open(UP+fn+'.csv','w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f,lineterminator='\r\n'); w.writerow(head); w.writerows(rows)
# ZIP-Teile < 90 MB
parts=[[]]; sz=0
for nf in sorted(files):
    s=os.path.getsize(files[nf])
    if sz+s>88e6: parts.append([]); sz=0
    parts[-1].append(nf); sz+=s
zn=[]
for i,pp in enumerate(parts,1):
    z=UP+fn+(f'_Teil{i}' if len(parts)>1 else '')+'.zip'; zn.append(os.path.basename(z))
    with zipfile.ZipFile(z,'w',zipfile.ZIP_STORED) as zf:
        for nf in pp: zf.write(files[nf],nf)
# Vorschau-JPG je Design (Shirt-Grau, 1500 px)
for nf,p in files.items():
    if nf.endswith(('_hoodie.png','_mug.png','_wrap.png','_hat.png')): continue
    im=Image.open(p).convert('RGBA'); dark=nf.endswith(' D.png') or (designs.get(nf[:-4])=='L16' and not nf.endswith(' H.png'))
    bg=Image.new('RGBA',im.size,'#3A3A3C' if dark else '#D4D4D6'); bg.alpha_composite(im); bg=bg.convert('RGB'); bg.thumbnail((1500,1800))
    pre='IL_' if designs.get(nf[:-4],'').startswith('il') else ''
    bg.save(AR+pre+nf[:-4].replace(' ','_')+'.jpg',quality=85)
print(fn, 'designs',len(designs),'products',len(rows),'zips',zn,[round(os.path.getsize(UP+z)/1e6,1) for z in zn])
from collections import Counter; print(Counter(designs.values()))
