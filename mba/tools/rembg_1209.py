# 09.12.: Freistellen Mockup-/Papier-Bilder nach Steuerung gemini_mockup_freistellen (rembg isnet-general-use)
import sys, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
from rembg import new_session, remove
S=new_session('isnet-general-use'); A='/home/claude/pins/mba/src/api/'; O='/home/claude/pins/mba/src/cut/'
for f in sys.argv[1:]:
    im=Image.open(A+f).convert('RGB'); m=np.asarray(remove(im,session=S,only_mask=True))>127
    m=ndimage.binary_fill_holes(ndimage.binary_closing(m,iterations=4))
    lab,n=ndimage.label(m); sz=ndimage.sum(m,lab,range(1,n+1)); m=np.isin(lab,1+np.where(sz>=0.0003*m.size)[0])
    al=Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))
    ys,xs=np.where(m); rgba=im.copy(); rgba.putalpha(al); rgba=rgba.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
    rgba.save(O+f.replace('.jpg','.png')); print(f,rgba.size,im.size)
