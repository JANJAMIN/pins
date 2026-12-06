import numpy as np, json, re, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage
SRC='/home/claude/pins/mba/src/api/'; OUT='/tmp/kt/gem/out/'; os.makedirs(OUT,exist_ok=True)
FONT='/tmp/kt/fonts/Caprasimo-Regular.ttf'
HEART=(json.load(open('/home/claude/pins/mba/run/2026-12-02/ilA_cfg.json'))['heart_half'])
CREAM=(0xF4,0xEF,0xE6); INK=(0x1A,0x1A,0x1A); RED=(0xBF,0x37,0x36)
rng=np.random.default_rng(7)
def cut(fn, minsize=400):
    a=np.asarray(Image.open(SRC+fn).convert('RGB')).astype(int); lum=a.mean(2)
    lab,n=ndimage.label(lum>232); border=set(np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]))-{0}
    alpha=np.where(np.isin(lab,list(border)),0,255).astype(np.uint8)
    lab2,n2=ndimage.label(alpha>0); sizes=ndimage.sum(alpha>0,lab2,range(1,n2+1))
    alpha=np.where(np.isin(lab2,1+np.where(sizes>minsize)[0]),alpha,0).astype(np.uint8)
    ys,xs=np.where(alpha>0); y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max()
    al=Image.fromarray(alpha).filter(ImageFilter.GaussianBlur(1.2))
    rgba=Image.fromarray(np.dstack([a.astype(np.uint8),np.asarray(al)]),'RGBA').crop((x0,y0,x1+1,y1+1))
    return rgba
def sticker(m, r=22):
    # Fix 06.12.: erst Flaeche um r+4 px vergroessern, DANN Rand aufziehen (vorher am Bildrand abgeschnitten)
    pad=r+4; al=np.asarray(m.split()[3])>40
    dd=np.zeros((m.height+2*pad,m.width+2*pad),bool); dd[pad:pad+m.height,pad:pad+m.width]=al
    dd=ndimage.binary_fill_holes(ndimage.binary_dilation(dd,iterations=r))
    assert not (dd[0].any() or dd[-1].any() or dd[:,0].any() or dd[:,-1].any()), 'Sticker-Rand beruehrt Bildkante'
    c=Image.new('RGBA',(m.width+2*pad,m.height+2*pad),(0,0,0,0))
    st=Image.fromarray(np.where(dd,255,0).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5))
    c.paste(Image.new('RGBA',c.size,CREAM+(255,)),(0,0),st); c.alpha_composite(m,(pad,pad)); return c
def distress(img, amt=0.13):
    a=np.asarray(img).copy(); h,w=a.shape[:2]
    n=rng.random((h//6+1,w//6+1)); n=np.kron(n,np.ones((6,6)))[:h,:w]
    blur=ndimage.gaussian_filter(rng.random((h,w)),2)
    mask=(n<amt*0.55)|(blur>0.5+0.5*(1-amt)*0.32)
    a[...,3]=np.where(mask,0,a[...,3]); return Image.fromarray(a,'RGBA')
def text_img(txt, color, h=520):
    f=ImageFont.truetype(FONT,h); bb=f.getbbox(txt); im=Image.new('RGBA',(bb[2]-bb[0]+20,bb[3]-bb[1]+20),(0,0,0,0))
    ImageDraw.Draw(im).text((10-bb[0],10-bb[1]),txt,font=f,fill=color+(255,)); return im
def heart(h, color):
    pts=[(x,y) for x,y in HEART]; full=pts+[(-x,y) for x,y in reversed(pts)]
    xs=[p[0] for p in full]; ys=[p[1] for p in full]; w0=max(xs)-min(xs); h0=max(ys)-min(ys); s=h/h0
    im=Image.new('RGBA',(int(w0*s)+4,int(h)+4),(0,0,0,0))
    ImageDraw.Draw(im).polygon([((x-min(xs))*s+2,(y-min(ys))*s+2) for x,y in full],fill=color+(255,)); return im
def stackv(parts, gap):
    W=max(p.width for p in parts); H=sum(p.height for p in parts)+gap*(len(parts)-1)
    c=Image.new('RGBA',(W,H),(0,0,0,0)); y=0
    for p in parts: c.alpha_composite(p,((W-p.width)//2,y)); y+=p.height+gap
    return c
def fitw(im,w):
    s=w/im.width; return im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
def block(layout, mot, word, shade):
    col=INK if shade=='H' else CREAM
    m=sticker(mot) if shade=='D' else mot
    if layout==4: return fitw(m,2950), 2950
    if layout==2:
        g=fitw(m,2600); t=distress(fitw(text_img(word,col),2600 if len(word)>8 else 2000)); return stackv([g,t],140), 2600
    if layout==1:
        g=fitw(m,2350); hi=text_img('I',col,820); hh=heart(hi.height*0.95, RED)
        row=Image.new('RGBA',(hi.width+hh.width+60,max(hi.height,hh.height)),(0,0,0,0)); row.alpha_composite(hi,(0,(row.height-hi.height)//2)); row.alpha_composite(hh,(hi.width+60,(row.height-hh.height)//2))
        w2=text_img(word,col); top=distress(stackv([row,w2],60)); top=fitw(top,min(2600,int(top.width*0.0+2600)) if top.width>2600 else top.width)
        top=fitw(top,min(2600,max(1400,top.width)))
        return stackv([top,g],160), 2600
def place(bl, W,H, maxh):
    s=min(1.0, maxh/bl.height); b=bl.resize((round(bl.width*s),round(bl.height*s)),Image.LANCZOS) if s<1 else bl
    c=Image.new('RGBA',(W,H),(0,0,0,0)); c.alpha_composite(b,((W-b.width)//2,590)); return c
D=json.load(open('/tmp/kt/gem/designs.json'))
cache={}
for d in D:
    if d['src'] not in cache: cache[d['src']]=cut(d['src'], d.get('minsize',400))
    bl,_=block(d['layout'],cache[d['src']],d.get('word',''),d['shade'])
    tee=place(bl,4500,5400,3550); hood=place(bl,4500,4050,4050-590-150)
    tee.save(OUT+d['id']+'.png',optimize=True); hood.save(OUT+d['id']+'_hoodie.png',optimize=True)
    pv=Image.new('RGB',(4500,5400),(212,212,214) if d['shade']=='H' else (58,58,60)); pv.paste(tee,(0,0),tee); pv.resize((1500,1800)).save(OUT+d['id'].replace(' ','_')+'.jpg',quality=85)
    print(d['id'],bl.size)
