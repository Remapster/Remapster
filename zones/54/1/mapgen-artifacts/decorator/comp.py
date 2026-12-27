import sys,re
sys.path.insert(0,'.')
from lxml import etree
from shapely.geometry import *
from shapely.ops import unary_union,polygonize
from PIL import Image,ImageDraw
t=etree.parse('drawing.svg')
fl=[];walls=[]
for e in t.iter('{*}path'):
    d=e.get('d'); 
    subs=[]
    for s in re.split(r'(?=M)',d):
        n=[float(v) for v in re.findall(r'-?\d+\.?\d*',s)]
        p=list(zip(n[::2],n[1::2]))
        if p: subs.append((p,'Z' in s.upper()))
    i=e.get('id')
    if i=='floor-70': print(d[:300], set(re.findall('[A-Za-z]',d)))
    if i.startswith('floor'):
        g=Polygon()
        for p,_ in subs:
            if len(p)>2: g=g.symmetric_difference(Polygon(p).buffer(0))
        fl.append((i,g))
    else: walls.append((i,subs,e.get('class')))
F=unary_union([g for _,g in fl])
rest=box(0,0,2048,2048).difference(F.buffer(.1))
im=Image.new('RGB',(1000,1250),'white');dr=ImageDraw.Draw(im)
import colorsys
ps=sorted(rest.geoms if rest.geom_type!='Polygon' else [rest],key=lambda g:-g.area)
for k,g in enumerate(ps):
    c=g.representative_point(); print(k,round(g.area),[round(v) for v in g.bounds],round(c.x),round(c.y))
    dr.polygon([(x-500,y-350) for x,y in g.exterior.coords],fill=tuple(int(255*v) for v in colorsys.hsv_to_rgb(k*.37%1,.4,1)))
    for h in g.interiors: dr.polygon([(x-500,y-350) for x,y in h.coords],fill='#ddd')
for i,s,_ in walls:
    for p,z in s: dr.line([(x-500,y-350) for x,y in p+(p[:1] if z else [])],fill='black',width=2)
for k,g in enumerate(ps):
    c=g.representative_point(); dr.text((c.x-505,c.y-355),str(k),fill='red')
im.save('scratch/comp.png')
