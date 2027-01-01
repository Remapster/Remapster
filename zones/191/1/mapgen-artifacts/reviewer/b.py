import json,re,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
a=np.array(Image.open('heightmap.L0.webp').convert('RGBA')).astype(float)
h=a[...,0]/255*(7.728+5.23)-5.23; empty=a[...,3]<128
s=open('drawing.svg').read()
W=4096
def poly(d): return [(float(x)*2,float(y)*2) for x,y in re.findall(r'(-?[\d.]+),(-?[\d.]+)',d)]
outl={}
for m in re.finditer(r'<path[^>]*?id="(wall-\d+)"[^>]*>',s):
    outl[m[1]]=poly(re.search(r' d="([^"]*)"',m[0])[1])
ho=np.where(empty,-99,h)
# local ground: median of low values via min filter
g=nd.percentile_filter(np.where(empty,50,h)[::4,::4],25,size=31)
g=np.kron(g,np.ones((4,4)))
up=empty|(h>g+1.2)
lab,n=nd.label(up)
objs=nd.find_objects(lab)
cov=np.zeros((W,W),int)
im=Image.new('I',(W,W),0);dr=ImageDraw.Draw(im)
for i,(k,p) in enumerate(outl.items()): dr.polygon(p,fill=i+1)
cov=np.array(im)
names=list(outl)
water=[tuple(map(int,m)) for m in re.findall(r'\((\d+), (\d+)\) to \((\d+), (\d+)\)',open('brief.md').read())]
pools=[(1056,416),(672,932),(736,1248),(1056,1504),(920,596),(1240,852),(668,1236),(920,1236),(1112,1492),(1304,1620)]
for i,o in enumerate(objs):
    if o is None: continue
    y,x=o; hh=(y.stop-y.start)/2; ww=(x.stop-x.start)/2
    if max(hh,ww)<8 or max(hh,ww)>45: continue
    m=lab[o]==i+1; c=set(cov[o][m])-{0}
    if c: continue
    area=m.sum()/4
    if area<35: continue
    cx=(x.start+x.stop)/4; cy=(y.start+y.stop)/4
    e=empty[o][m].mean(); top=(h-g)[o][m&~empty[o]]; top=top.max() if top.size else 0
    wt=any(abs((w[0]+w[2])/2-cx)<5 and abs((w[1]+w[3])/2-cy)<5 for w in water)
    print(f'UNDRAWN ({cx:.0f},{cy:.0f}) {ww:.0f}x{hh:.0f} area {area:.0f} empty {e:.2f} top+{top:.1f} {"puddle" if wt else ""}')
print('--- outlines')
for i,k in enumerate(names):
    m=cov==i+1; p=outl[k]; xs=[q[0]/2 for q in p]; ys=[q[1]/2 for q in p]
    print(k,f'({np.mean(xs):.0f},{np.mean(ys):.0f}) {max(xs)-min(xs):.0f}x{max(ys)-min(ys):.0f} up {up[m].mean():.2f} empty {empty[m].mean():.2f} top {((h-g)[m&~empty].max() if (m&~empty).any() else 0):.1f}')
