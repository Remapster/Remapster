"""Finds more ramps: places on the drawn bank where the height climbs evenly (max step per px small) across it."""
import sys,re
S='./';sys.path.insert(0,S)
import numpy as np,measure
from lxml import etree
f,k,o=measure.heights('fort',440,640,1620,1480)
def H(x,y):
    i=((y-o[1])*k).astype(int);j=((x-o[0])*k).astype(int);return f[i,j]
hit=[]
for e in etree.parse(S+'out/drawing.svg').iter('{*}path'):
    if e.get('data-layer')!='walls' or e.get('class')!='rm-s-wall' or e.getparent().get('id') in('high-ground','huts'):continue
    p=np.array([[float(a) for a in q.split(',')] for q in re.findall(r'-?[\d.]+,-?[\d.]+',e.get('d'))])
    if 'Z' in e.get('d'):p=np.vstack([p,p[:1]])
    for a,b in zip(p,p[1:]):
        L=np.hypot(*(b-a))
        for t in np.arange(0,1,1/max(L,1)):
            c=a+(b-a)*t;best=9
            n0=np.arctan2(*(b-a)[::-1])+np.pi/2
            for d in np.radians(np.arange(-60,61,15)):
                s=np.arange(-9,9.1,.5);x=c[0]+s*np.cos(n0+d);y=c[1]+s*np.sin(n0+d);h=H(x,y)
                if np.isfinite(h).all() and abs(h[0]-h[-1])>2.6 and h.max()<4.5: best=min(best,np.abs(h[3:]-h[:-3]).max())
            if best<0.8:hit.append((e.get('id'),round(c[0]),round(c[1]),round(best,2)))
last=None
for h in hit:
    if last is None or h[0]!=last[0] or np.hypot(h[1]-last[1],h[2]-last[2])>4:print(h)
    last=h
