import sys; sys.path.insert(0,'/home/claude/pinwork')
from PIL import Image,ImageChops
import ilove
MOCK={'w1':('/mnt/user-data/uploads/T-Shirt Mockups/White_tshirts_1.jpg',(500,545,385)),
      'w2':('/mnt/user-data/uploads/T-Shirt Mockups/White_tshirts_2.jpg',(500,535,385))}
_mc={}
def make(art,mock,out):
    path,(cx,top,w)=MOCK[mock]
    if path not in _mc:_mc[path]=Image.open(path).convert('RGB').resize((1000,1500),Image.LANCZOS)
    base=_mc[path].copy()
    d=ilove.render(art); b=d.getbbox(); d=d.crop((0,b[1],d.width,b[3]))
    s=w/4230; d=d.resize((round(d.width*s),round(d.height*s)),Image.LANCZOS)
    x,y=int(cx-d.width/2),int(top)
    layer=Image.new('RGB',base.size,'white'); layer.paste(d,(x,y),d)
    mult=ImageChops.multiply(base,layer)          # Stoff-Falten bleiben sichtbar
    mask=Image.new('L',base.size,0); mask.paste(d.split()[3].point(lambda v:int(v*0.96)),(x,y))
    base.paste(mult,(0,0),mask); base.save(out,quality=90); return out
if __name__=='__main__': make(sys.argv[1],sys.argv[2],sys.argv[3])

from PIL import ImageDraw, ImageFont
def make_variant(art,mock,out,line1,line2):
    """Wie make(), plus cremefarbenes Label oben (frischer Pin für Gewinner)."""
    make(art,mock,out)
    im=Image.open(out); g=ImageDraw.Draw(im)
    f1=ImageFont.truetype('/home/claude/pinwork/Caprasimo.ttf',58); f2=ImageFont.truetype('/home/claude/pinwork/Caprasimo.ttf',36)
    w=max(g.textlength(line1,font=f1),g.textlength(line2,font=f2))+90
    x0=(1000-w)/2; g.rounded_rectangle([x0,40,x0+w,190],radius=34,fill=(244,239,230))
    g.text((500,100),line1,font=f1,fill=(191,55,54),anchor='mm'); g.text((500,156),line2,font=f2,fill=(30,30,30),anchor='mm')
    im.save(out,quality=90)

def make_art(d,mock,out,maxh=470):
    """Beliebige RGBA-Grafik (zugeschnitten) auf weißes Mockup."""
    path,(cx,top,w)=MOCK[mock]
    if path not in _mc:_mc[path]=Image.open(path).convert('RGB').resize((1000,1500),Image.LANCZOS)
    base=_mc[path].copy(); d=d.crop(d.getbbox())
    s=min(w/d.width,maxh/d.height); d=d.resize((round(d.width*s),round(d.height*s)),Image.LANCZOS)
    x,y=int(cx-d.width/2),int(top)
    layer=Image.new('RGB',base.size,'white'); layer.paste(d,(x,y),d)
    mult=ImageChops.multiply(base,layer)
    mask=Image.new('L',base.size,0); mask.paste(d.split()[3].point(lambda v:int(v*0.96)),(x,y))
    base.paste(mult,(0,0),mask); base.save(out,quality=90); return out

FUR={'Bee':(245,205,60),'Ladybug':(200,40,40),'Pig':(240,170,180),'Penguin':(40,40,45),'Camel':(200,160,110),'Dragon':(70,140,80),'Bear':(120,85,60),
     'Bunny':(235,235,235),'Cat':(150,150,150),'Cow':(240,240,240),'Dino':(90,160,90),'Dog':(160,115,75),'Fox':(225,120,50),'Frog':(110,170,80),
     'Mouse':(165,165,170),'Owl':(140,105,75),'Panda':(240,240,240),'Shark':(120,135,150),'Tiger':(235,140,50),'Unicorn':(245,240,250),'Alien':(140,200,110),'Devil':(190,35,35),'Mermaid':(40,150,150),'Monster':(120,80,170),'Vampire':(30,30,35)}
def make_tinted(d,mock,out,color,maxh=520):
    """Weißes Mockup auf Shirtfarbe einfärben (für Kostüm-Designs, Shirtfarbe = Fell), dann Grafik drauf."""
    path,(cx,top,w)=MOCK[mock]
    if path not in _mc:_mc[path]=Image.open(path).convert('RGB').resize((1000,1500),Image.LANCZOS)
    base=_mc[path].copy()
    hsv=base.convert('HSV'); h,s,v=hsv.split()
    m=Image.merge('RGB',(v,s,v)).convert('L')
    mask=Image.eval(v,lambda x:255 if x>165 else 0); smask=Image.eval(s,lambda x:255 if x<60 else 0)
    mask=ImageChops.multiply(mask,smask)
    tint=ImageChops.multiply(base,Image.new('RGB',base.size,color))
    if sum(color)<200: tint=Image.eval(tint,lambda x:x)  # dunkle Farben bleiben dunkel
    base.paste(tint,(0,0),mask)
    d=d.crop(d.getbbox()); s_=min(w*1.15/d.width,maxh/d.height); d=d.resize((round(d.width*s_),round(d.height*s_)),Image.LANCZOS)
    base.paste(d,(int(cx-d.width/2),int(top-20)),d); base.save(out,quality=90); return out
