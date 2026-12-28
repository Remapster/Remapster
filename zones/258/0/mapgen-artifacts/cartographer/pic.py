import pickle,sys
from PIL import Image,ImageDraw
import numpy as np
F,B=pickle.load(open('scratch/fb.pkl','rb'))
H=np.load('scratch/H.npy')
def pic(x0,y0,x1,y1,z,out):
    h=H[int(y0*2):int(y1*2),int(x0*2):int(x1*2)]
    im=np.zeros(h.shape+(3,),np.uint8)+255
    im[h>-90]=(120,140,110); im[h>-4.5]=(200,180,140); im[h>7]=(230,210,190)
    im=Image.fromarray(im).resize((int((x1-x0)*z),int((y1-y0)*z)),0)
    d=ImageDraw.Draw(im)
    for g,c in((B,(0,0,255)),(F,(220,0,0))):
        for p in (g.geoms if hasattr(g,'geoms') else [g]):
            for r in [p.exterior,*p.interiors]: d.line([((x-x0)*z,(y-y0)*z) for x,y in r.coords],fill=c,width=2)
    im.save(out)
a=[float(v) for v in sys.argv[1:6]]; pic(*a,sys.argv[6])
