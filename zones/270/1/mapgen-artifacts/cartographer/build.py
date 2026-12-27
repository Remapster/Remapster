# Builds out/drawing.svg: the traced lines, joined by the pairs below (each checked in the pictures),
# plus the hand-drawn walls of the ways the tracer left out. Floors are the faces between those walls.
import re,math,sys
import numpy as np
from PIL import Image
from lxml import etree
from shapely.geometry import LineString,Polygon,Point,MultiPolygon,box
from shapely.ops import unary_union,polygonize,substring
from shapely import STRtree
L={}
for p in etree.parse('walls.svg').iter('{*}path'):
    d=p.get('d'); L[p.get('id')[6:]]=[tuple(map(float,x.split(','))) for x in re.findall(r'-?[\d.]+,-?[\d.]+',d)]
    if 'Z' in d.upper() and L[p.get('id')[6:]][0]!=L[p.get('id')[6:]][-1]: L[p.get('id')[6:]].append(L[p.get('id')[6:]][0])
# ground of the height map, at 2048
a=np.asarray(Image.open('heightmap.caves.webp'))[...,3]>127
a=a.reshape(2048,2,2048,2).sum((1,3))>=2
rects=[]
for y in range(2048):
    r=np.flatnonzero(np.diff(np.r_[0,a[y].astype(int),0]))
    rects+=[box(s,y-.01,e,y+1.01) for s,e in zip(r[::2],r[1::2])]
M=unary_union(rects).buffer(1.2).buffer(-1.6).buffer(.4)
polys=list(M.geoms) if hasattr(M,'geoms') else [M]
rings=[LineString(r.coords) for p in polys for r in [p.exterior,*p.interiors] if r.length>40]
def edge(p,q):
    "the ground's edge from p to q"
    R=min(rings,key=lambda r:r.distance(Point(p))+r.distance(Point(q)))
    s,e=R.project(Point(p)),R.project(Point(q)); n=R.length
    if s<=e: A=substring(R,s,e).coords[:]; B=(substring(R,e,n).coords[:]+substring(R,0,s).coords[:])[::-1]
    else: A=substring(R,e,s).coords[:][::-1]; B=substring(R,s,n).coords[:]+substring(R,0,e).coords[:]
    c=min((A,B),key=lambda c:LineString(c).length if len(c)>1 else 0)
    c=LineString(c).simplify(1.2).coords[:] if len(c)>1 else c
    return c[1:-1]
W=lambda *p:[tuple(map(float,q)) for q in p]
def cut(k,p,q):
    c=L[k]; i,j=c.index(tuple(map(float,p))),c.index(tuple(map(float,q))); return i,j
def despike(c):
    "drop needles: a sharp turn with a short leg"
    c=list(c); again=True
    while again:
        again=False
        for i in range(1,len(c)-1):
            a,b,d=c[i-1],c[i],c[i+1]
            u,v=(a[0]-b[0],a[1]-b[1]),(d[0]-b[0],d[1]-b[1]); lu,lv=math.hypot(*u),math.hypot(*v)
            if lu*lv==0 or (min(lu,lv)<11 and (u[0]*v[0]+u[1]*v[1])/(lu*lv)>.5):
                del c[i]; again=True; break
    return c
def simp(c,t=1.4): return LineString(despike(c)).simplify(t).coords[:]
