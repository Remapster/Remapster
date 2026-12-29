from PIL import Image, ImageDraw
import numpy as np, json
im=np.asarray(Image.open('views/field-depth-0-0-512.png').convert('RGB')).astype(float)
# plot area: 0..512 -> 34..1534
s=1500/512; px=lambda u:34+u*s
L=im[...,0]+im[...,1]+im[...,2]*0
def at(u,v):
    a=L[int(px(v))-1:int(px(v))+2,int(px(u))-1:int(px(u))+2]; return float(np.median(a))
cal=[(-1,240,220),(31.36,172,140),(39.97,200,135),(39.5,223,316),(41.15,215,345),(47.67,150,352),(28.78,210,395),(31.03,340,178),(52.29,290,350),(71.03,199,348),(63.04,188,121)]
pts=sorted((at(u,v),h) for h,u,v in cal); print(pts)
from scipy import ndimage as nd
S=4  # px per m.u.
W=np.zeros((2048,2048),bool)
m=Image.new('1',(2048,2048)); d=ImageDraw.Draw(m)
g=json.load(open('walkable.geojson'))
for f in g['features']:
    r=f['geometry']['coordinates']
    d.polygon([(x*S,y*S) for x,y in r[0]],fill=1)
    for h in r[1:]: d.polygon([(x*S,y*S) for x,y in h],fill=0)
W=np.asarray(m)
c=(np.arange(2048)+.5)/S
I=np.clip((34+c*s).astype(int),0,1567)
LL=nd.median_filter(L,3)[np.ix_(I,I)]
H=np.interp(LL,[p for p,_ in pts],[h for _,h in pts],right=95)
H=np.where(W,H,np.nan); np.save('scratch/H.npy',H)
print('     '+''.join(f'{x:4}' for x in range(120,356,6)))
for y in range(114,420,6):
    print(f'{y:4} '+''.join((lambda q:'   .' if np.isnan(q).mean()>.6 else f'{np.nanmedian(q):4.0f}')(H[y*S:(y+3)*S,x*S:(x+3)*S]) for x in range(120,356,6)))
hist=np.histogram(H[W],bins=range(20,96,2)); print(list(zip(hist[1],(hist[0]/16).astype(int))))
