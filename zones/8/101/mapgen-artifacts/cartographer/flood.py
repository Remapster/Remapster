import sys,json,numpy as np
from scipy import ndimage as nd
from PIL import Image,ImageDraw
sys.path.insert(0,'.')
import measure
H=np.array(measure.heights('ground',0,0,2048,2048)[0] if isinstance(measure.heights('ground',0,0,2048,2048),tuple) else measure.heights('ground',0,0,2048,2048),float)
print(H.shape,np.nanmin(H),np.nanmax(H))
np.save('scratch/H.npy',H)
F=np.where(np.isnan(H),99,H)
F=nd.median_filter(F,3)
def ok(lim):
    gx=np.abs(np.roll(F,-2,1)-np.roll(F,2,1))/1.25; gy=np.abs(np.roll(F,-2,0)-np.roll(F,2,0))/1.25
    return np.hypot(gx,gy)<lim
im=Image.open('views/texture.ground-560-420-1500-1640-x1.png').convert('RGB') if 0 else None
out=np.zeros(H.shape+(3,),np.uint8)+255
g=np.clip((F-(-12))/32,0,1); out[...]=(80+g[...,None]*170).astype(np.uint8)
for lim,col in((1.0,(255,120,120)),(0.8,(255,220,90)),(0.6,(120,220,120))):
    m=ok(lim); l,n=nd.label(m); 
    a=l[640,870]; r=l==a; print(lim,r.sum()/10.24,[int(l[y,x]==a) for x,y in((1010,880),(1250,1100),(760,1050),(860,1200),(1300,1400),(1450,1560),(640,1260),(630,900))])
    out[r]=(out[r]*.45+np.array(col)*.55).astype(np.uint8); np.save(f'scratch/r{lim}.npy',r)
Image.fromarray(out[480:1360,560:1480]).resize((1840,1760),0).save('scratch/flood.png')
