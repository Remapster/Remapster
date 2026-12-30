from h2 import *
from PIL import Image, ImageDraw
import colorsys
def hts(z=8):
    Zf=np.clip((Z+22)/50,0,1); 
    im=np.stack([np.interp(Zf*4,[0,1,2,3,4],c) for c in ([60,0,110,255,170],[90,200,220,170,30],[200,200,60,30,20])],-1)
    im[np.isnan(Z)]=(150,150,150)
    return im.astype(np.uint8)
def base(box,z,im=None):
    im=Image.fromarray(hts() if im is None else im)
    x0,y0,x1,y1=box
    return im.crop([int((x0-o[0])*k),int((y0-o[1])*k),int((x1-o[0])*k),int((y1-o[1])*k)]).resize((int((x1-x0)*z),int((y1-y0)*z)),0)
def outline(im,g,box,z,c,w=1):
    d=ImageDraw.Draw(im)
    for p in getattr(g,'geoms',[g]):
        if p.geom_type=='LineString': rs=[p]
        elif p.geom_type=='Polygon': rs=[p.exterior,*p.interiors]
        else: continue
        for r in rs: d.line([((x-box[0])*z,(y-box[1])*z) for x,y in r.coords],fill=c,width=w)
