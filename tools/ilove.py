"""Python-Port von drawBase() aus render_upload.js (config 2026-10-19): I Love Grafik 4500x5400, transparent."""
import json,re
from PIL import Image,ImageDraw,ImageFont
D='/home/claude/pinwork/'
FONT=D+'Caprasimo.ttf'; HALF=json.load(open(D+'heart.json'))
L=dict(cap=860,top=260,maxw=0.94,heart_h=0.955,gap_i_heart=0.24,gap_line=0.265)
W,H=4500,5400; MAXW=int(W*L['maxw']); CAP=L['cap']; TOP=L['top']
HP=HALF+[[-x,y] for x,y in reversed(HALF)]; HPW=2*max(p[0] for p in HALF)
_f=ImageFont.truetype(FONT,1000); _b=_f.getbbox('H',anchor='ls'); CAPR=-_b[1]/1000
_fc={}
def font(c):
    s=int(round(c/CAPR))
    if s not in _fc:_fc[s]=ImageFont.truetype(FONT,s)
    return _fc[s]
def ink(t,c):
    b=font(c).getbbox(t,anchor='ls'); return b[2]-b[0],b[0]
def parse(art):
    m=re.match(r'^i love my (.+)$',art,re.I)
    if m:return ['I','♥','MY'],m.group(1)
    m=re.match(r'^i love (.+)$',art,re.I); return ['I','♥'],(m.group(1) if m else art)
def capfor(ls):
    c=CAP
    while c>200 and max(ink(l,c)[0] for l in ls)>MAXW:c-=10
    return c
def split(w):
    p=w.split(' ')
    if len(p)<2:return [w]
    best=None
    for i in range(1,len(p)):
        a=[' '.join(p[:i]),' '.join(p[i:])];s=max(len(a[0]),len(a[1]))
        if not best or s<best[0]:best=(s,a)
    return best[1]
def render(art,text=(0,0,0),heart=(191,55,54)):
    im=Image.new('RGBA',(W,H),(0,0,0,0));g=ImageDraw.Draw(im)
    segs,word=parse(art); word=word.upper() if False else word
    hh=L['heart_h']*CAP; hw=HPW*hh; gap=L['gap_i_heart']*CAP
    ws=[hw if s=='♥' else ink(s,CAP)[0] for s in segs]
    x=(W-(sum(ws)+gap*(len(segs)-1)))/2
    for s,w in zip(segs,ws):
        if s=='♥':
            ox=x+hw/2; oy=TOP+(CAP-hh)/2
            g.polygon([(ox+px*hh,oy+py*hh) for px,py in HP],fill=heart)
        else:
            g.text((x-ink(s,CAP)[1],TOP+CAP),s,font=font(CAP),fill=text,anchor='ls')
        x+=w+gap
    lines=[word]; sp=split(word)
    if capfor(lines)<0.6*CAP and len(sp)>1 and min(len(s) for s in sp)>=4 and capfor(sp)>capfor(lines)*1.15: lines=sp
    c2=capfor(lines); y=TOP+CAP+L['gap_line']*CAP
    for l in lines:
        w,lft=ink(l,c2); g.text(((W-w)/2-lft,y+c2),l,font=font(c2),fill=text,anchor='ls'); y+=c2*1.45
    return im
