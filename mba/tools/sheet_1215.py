# Kontaktbogen aus PNG-Ordnern: python3 sheet_1215.py out.png dir:bg [dir:bg ...]  (nur Tee-Grafiken, ohne _hoodie etc.)
import sys, os
from PIL import Image, ImageDraw
items=[]
for a in sys.argv[2:]:
    d,bg=a.split(':')
    for f in sorted(os.listdir(d)):
        if f.endswith('.png') and not any(f.endswith(s) for s in ('_hoodie.png','_mug.png','_wrap.png','_hat.png','_poster.png','_square.png','_case.png','_journal.png','_back.png')): items.append((os.path.join(d,f),'#'+bg))
W,Hh,C=180,230,12; rows=(len(items)+C-1)//C
S=Image.new('RGB',(W*C,Hh*rows),'white'); dr=ImageDraw.Draw(S)
for i,(p,bg) in enumerate(items):
    im=Image.open(p).convert('RGBA'); im.thumbnail((W,W*1.2)); t=Image.new('RGBA',(W,int(W*1.2)),bg); t.alpha_composite(im,((W-im.width)//2,0))
    x,y=(i%C)*W,(i//C)*Hh; S.paste(t.convert('RGB'),(x,y)); dr.text((x+2,y+int(W*1.2)+2),os.path.basename(p)[:30],fill='black')
S.save(sys.argv[1]); print(len(items),'tiles')
