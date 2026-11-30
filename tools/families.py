"""PIL-Port von render_families.js (varsity, sunset, fuel), Canvas 5000x6000, transparent, zugeschnitten."""
import math
from PIL import Image,ImageDraw,ImageFont
D='/home/claude/pinwork/'
CW,CH,CX,Y0=5000,6000,2500,60
FONT={'Grad':D+'Graduate.ttf','Cap':D+'Caprasimo.ttf','Arch':D+'ArchivoBlack.ttf'}
_c={}
def F(name,s):
    k=(name,int(s))
    if k not in _c:_c[k]=ImageFont.truetype(FONT[name],int(s))
    return _c[k]
def hexc(h):h=h.lstrip('#');return tuple(int(h[i:i+2],16) for i in (0,2,4))
def ink(g,t,f):
    b=g.textbbox((0,0),t,font=f,anchor='ls');return b  # l,t,r,b relative to baseline origin
def spacedW(g,t,f,sp): return sum(g.textlength(c,font=f) for c in t)+sp*(len(t)-1)
def fit(g,t,fn,maxW,maxS,minS,spk=0):
    s=maxS
    while s>=minS:
        f=F(fn,s); w=spacedW(g,t,f,spk*s) if spk else (lambda b:b[2]-b[0])(ink(g,t,f))
        if w<=maxW:return s
        s-=10
    raise ValueError('zu lang: '+t)
def textC(g,t,f,cx,top,col,sp=0):
    b=ink(g,t,f); a=-b[1]; base=top+a
    if not sp: g.text((cx-(b[2]-b[0])/2-b[0],base),t,font=f,fill=col,anchor='ls')
    else:
        x=cx-spacedW(g,t,f,sp)/2
        for c in t: g.text((x,base),c,font=f,fill=col,anchor='ls'); x+=g.textlength(c,font=f)+sp
    return base+b[3]
def varsity(g,top,word,role,T,A):
    top,word,role=(top or 'PROUD').upper(),word.upper(),role.upper()
    def bar(y): g.rectangle([CX-1500,y,CX+1500,y+55],fill=A); return y+55+170
    s=fit(g,top,'Grad',3600,330,200,0.33); y=textC(g,top,F('Grad',s),CX,Y0,T,0.33*s)+170; y=bar(y)
    s=fit(g,word,'Grad',4000,1050,320); y=textC(g,word,F('Grad',s),CX,y,T)+170; y=bar(y)
    s=fit(g,role,'Grad',4000,830,300); textC(g,role,F('Grad',s),CX,y,A)
def sunset(im,g,w,T,A,P=('#F2B33D','#E8743B','#6B2D5C')):
    R=1650; cy=Y0+R
    m=Image.new('L',(CW,CH),0); ImageDraw.Draw(m).pieslice([CX-R,cy-R,CX+R,cy+R],180,360,fill=255)
    st=Image.new('RGBA',(CW,CH),(0,0,0,0)); sg=ImageDraw.Draw(st)
    for a,b,c in [(0,.321,P[0]),(.375,.571,P[1]),(.625,.768,A),(.821,.911,P[2]),(.955,1.0,P[2])]:
        sg.rectangle([CX-R-4,Y0+a*R,CX+R+4,Y0+b*R+(4 if b==1 else 0)],fill=hexc(c) if isinstance(c,str) else c)
    im.paste(st,(0,0),Image.composite(st.split()[3],Image.new('L',(CW,CH),0),m))
    s=fit(g,w,'Cap',3500,740,260); textC(g,w,F('Cap',s),CX,cy+0.17*R,T)
def fuel(g,verb,word,T,A):
    R=1150; cy=Y0+65+R
    g.arc([CX-R-65,cy-R-65,CX+R+65,cy+R+65],180,360,fill=T,width=130)
    g.line([(CX,cy-R),(CX,cy-R+200)],fill=T,width=72)
    for t,x in [('E',CX-0.72*R),('F',CX+0.72*R)]:
        f=F('Arch',290); b=ink(g,t,f); g.text((x-(b[2]-b[0])/2-b[0],cy-0.18*R),t,font=f,fill=T,anchor='ls')
    ang=math.radians(39.6); L=0.86*R
    g.line([(CX,cy),(CX+L*math.cos(ang),cy-L*math.sin(ang))],fill=A,width=115)
    g.ellipse([CX-158,cy-158,CX+158,cy+158],fill=T)
    y=cy+158+330; verb=verb.upper()
    s=fit(g,verb,'Arch',3800,330,200,0.23); y=textC(g,verb,F('Arch',s),CX,y,T,0.23*s)+150
    s=fit(g,word,'Cap',3900,900,300); textC(g,word,F('Cap',s),CX,y,T)
def render(kind,args,dark=True):
    T=hexc('#F4EFE6') if dark else hexc('#111111'); A=hexc('#BF3736')
    im=Image.new('RGBA',(CW,CH),(0,0,0,0)); g=ImageDraw.Draw(im)
    if kind=='varsity': varsity(g,*args,T,A)
    elif kind=='sunset': sunset(im,g,args[0],T,A)
    elif kind=='fuel': fuel(g,*args,T,A)
    return im.crop(im.getbbox())
