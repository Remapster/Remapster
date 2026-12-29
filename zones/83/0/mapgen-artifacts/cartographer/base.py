import json,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
Image.MAX_IMAGE_PIXELS=None
S=4
def load():
    im=np.asarray(Image.open('heightmap.field.webp'))
    return im
def rast(geoms,box=(0,0,2048,2048)):
    x0,y0,x1,y1=box
    m=Image.new('1',((x1-x0)*S,(y1-y0)*S));d=ImageDraw.Draw(m)
    for g in geoms:
        r=g['coordinates']
        polys=[r] if g['type']=='Polygon' else r
        for p in polys:
            t=Image.new('1',m.size);dd=ImageDraw.Draw(t)
            f=lambda q:[((a-x0)*S,(b-y0)*S) for a,b in q]
            dd.polygon(f(p[0]),fill=1)
            for h in p[1:]: dd.polygon(f(h),fill=0)
            m.paste(1,mask=t)
    return np.asarray(m)
