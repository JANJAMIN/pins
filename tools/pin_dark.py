"""Dunkle Pins: Querformat-Mockup unten, Label oben, 1000x1500."""
from PIL import Image,ImageFilter,ImageDraw,ImageFont,ImageChops
M='/mnt/user-data/uploads/BlackTMockups/'
MOCK={'plain':(M+'10.png',0.5,0.215,0.25,0.5,(236,236,236)),'xmas':(M+'Christmas Black T-shirt Mockup 25 (2).png',0.54,0.32,0.22,0.54,(58,36,26))}
CAP='/home/claude/pinwork/Caprasimo.ttf'
def make(art,mock,out,line1,line2):
    p,cx,top,wf,ccx,bg=MOCK[mock]; im=Image.open(p).convert('RGB'); W,H=im.size
    s=min(wf*W/art.width,0.36*H/art.height); a=art.resize((round(art.width*s),round(art.height*s)),Image.LANCZOS)
    x,y=int(cx*W-a.width/2),int(top*H)
    lay=im.copy(); lay.paste(a,(x,y),a)
    # leichte Stoffstruktur: Screen-Blend mit Original-Helligkeit
    im=Image.blend(lay,ImageChops.screen(lay,im),0.15)
    cw=int(0.75*W); x0=max(0,min(W-cw,int(ccx*W-cw/2))); crop=im.crop((x0,0,x0+cw,H))
    crop=crop.resize((1000,round(H*1000/cw)),Image.LANCZOS); ch=crop.height
    pin=Image.new('RGB',(1000,1500),bg)
    band=Image.new('RGB',(1000,1500-ch)); 
    pin.paste(crop,(0,1500-ch))
    g=ImageDraw.Draw(pin); f1=ImageFont.truetype(CAP,64); f2=ImageFont.truetype(CAP,40)
    bh=1500-ch; w=max(g.textlength(line1,font=f1),g.textlength(line2,font=f2))+100; w=min(w,960)
    x1=(1000-w)/2; y1=bh/2-95
    g.rounded_rectangle([x1,y1,x1+w,y1+190],radius=40,fill=(244,239,230))
    g.text((500,y1+70),line1,font=f1,fill=(191,55,54),anchor='mm'); g.text((500,y1+138),line2,font=f2,fill=(30,30,30),anchor='mm')
    pin.save(out,quality=90); return out
