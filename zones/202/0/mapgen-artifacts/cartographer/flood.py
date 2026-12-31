import json,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
im=np.array(Image.open('heightmap.arena.webp').convert('RGBA'));print(im.shape,im[1300,1100],im[1560,1060])
h=5.01+im[...,0]/255*29.9; ok=im[...,3]>0
print(h[1300,1100],h[1560,1060])
f=np.where(ok,h,np.nan)
# slope over 10px (.5 yalm) baseline, central
def d(ax):
    a=np.roll(f,5,ax);b=np.roll(f,-5,ax);return (b-a)/.5
s=np.hypot(d(0),d(1)); s=np.where(np.isfinite(s),s,99)
for lim in(0.9,1.0,1.2):
    m=s<lim; m=nd.binary_opening(m,iterations=4)
    l,n=nd.label(m); r=l==l[1300,1100]
    print(lim,r.sum()/400,'shelf',r[1560,1060],'bay',r[560,1280],'exit',r[487,560],'N',r[150,310],'bulge',r[750,1210],'pocket',r[385,930],'Wledge',r[1280,915],'NE',r[1120,1320],'NW',r[1110,970],'E',r[1310,1410])
    if lim==1.0: R=r
t=Image.open('texturemap.arena.webp').convert('RGB')
R2=nd.binary_dilation(R,iterations=4)
a=np.array(t); e=R2^nd.binary_erosion(R2,iterations=2); a[e]=[255,0,0]
o=Image.fromarray(a);dr=ImageDraw.Draw(o)
for x in json.load(open('walkable.geojson'))['features']:
    for r in x['geometry']['coordinates']: dr.line([tuple(p) for p in r],fill=(255,255,0),width=1)
o.crop((200,60,1450,860)).save('views/f1.png');o.crop((860,860,1460,1640)).resize((1200,1560)).save('views/f2.png')
np.save('scratch/R.npy',R2)
