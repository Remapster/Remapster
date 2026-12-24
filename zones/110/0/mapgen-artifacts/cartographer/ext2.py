import sys,json
import numpy as np, shapely
sys.path.insert(0,'.')
from scipy import ndimage as nd
from PIL import Image, ImageDraw
import measure as M
z=np.load('scratch/h.npz');g,op,sl,nm=z['g'],z['op'],z['sl'],z['nm']
U0,V0=400,280
# cliff mass: steep pixels, wide
st=sl>0.62
wide=nd.binary_opening(st,np.ones((9,9)),iterations=1)
rec=nd.binary_dilation(wide,iterations=2)&st
free=~rec&~nm
free=nd.binary_opening(free,nd.generate_binary_structure(2,1),iterations=3)
lab,n=nd.label(free)
def at(x,y):return lab[int((y-V0)*2),int((x-U0)*2)]
print('seeds',at(926,740),at(1090,540),at(1392,565),at(1421,650),at(1021,1792),at(1440,900),at(505,1420),at(1283,1023))
m=lab==at(926,740)
m=nd.binary_fill_holes(m|0) if False else m
p=M.mask_polygon(m,2,(U0,V0))
if p.geom_type!='Polygon':p=max(p.geoms,key=lambda q:q.area)
p=p.buffer(-2.5).buffer(5).buffer(-2.5)
if p.geom_type!='Polygon':p=max(p.geoms,key=lambda q:q.area)
print(p.area,len(p.interiors),[(round(shapely.Polygon(i).area),[round(b) for b in i.bounds]) for i in p.interiors])
json.dump(shapely.geometry.mapping(p),open('scratch/floor.json','w'))
q=p.simplify(2.0)
# ledges: narrow steep, inside floor
led=st&~rec&m
led=nd.binary_dilation(led,iterations=1)
ll,n=nd.label(led,np.ones((3,3)))
objs=nd.find_objects(ll);sz=nd.sum(led,ll,range(1,n+1))
im=Image.fromarray(np.dstack([np.where(m,235,150)]*3).astype('u1'))
a=np.array(im)
for i in range(n):
    if sz[i]>150:a[ll==i+1]=(200,40,40)
im=Image.fromarray(a);d=ImageDraw.Draw(im)
for r in [q.exterior,*q.interiors]:
    d.line([((x-U0)*2,(y-V0)*2) for x,y in r.coords],fill=(0,0,0),width=3)
for x,y in q.exterior.coords:d.ellipse([(x-U0)*2-4,(y-V0)*2-4,(x-U0)*2+4,(y-V0)*2+4],fill=(0,0,255))
print(len(q.exterior.coords))
im.resize((1300,1620)).save('scratch/floor.png')
