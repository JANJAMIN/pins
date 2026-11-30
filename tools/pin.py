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
