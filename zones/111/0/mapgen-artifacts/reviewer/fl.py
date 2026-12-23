import json,re,numpy as np
from PIL import Image,ImageDraw
import xml.etree.ElementTree as ET
S=4;X0,Y0,X1,Y1=540,440,1440,1620
def P(c):return [((x-X0)*S,(y-Y0)*S) for x,y in c]
g=json.load(open('walkable.geojson'))
print(len(g['features']),[f['properties'] for f in g['features'][:3]])
W=np.zeros(((Y1-Y0)*S,(X1-X0)*S),bool)
def rast(rings):
    im=Image.new('1',(W.shape[1],W.shape[0]));d=ImageDraw.Draw(im)
    a=np.zeros(W.shape,bool)
    for r in rings:
        im=Image.new('1',(W.shape[1],W.shape[0]));ImageDraw.Draw(im).polygon(P(r),fill=1);a^=np.array(im)
    return a
for f in g['features']:
    ge=f['geometry'];ps=ge['coordinates'] if ge['type']=='MultiPolygon' else [ge['coordinates']]
    for p in ps: 
        xs=[c[0] for c in p[0]];ys=[c[1] for c in p[0]]
        if (max(xs)-min(xs))*(max(ys)-min(ys))<4: continue
        W|=rast(p)
F=np.zeros(W.shape,bool)
for e in ET.parse('drawing.svg').iter():
    if e.tag.endswith('path') and 'floor' in e.get('id',''):
        rs=[[tuple(map(float,q.split(','))) for q in re.findall(r'[-\d.]+,[-\d.]+',s)] for s in e.get('d').split('M') if s.strip()]
        F|=rast(rs)
from scipy import ndimage as N
for name,D in(('walkable not drawn',W&~F),('drawn not walkable',F&~W)):
    D=N.binary_opening(D,iterations=5);l,n=N.label(D);print(name,n)
    for i,s in enumerate(N.find_objects(l),1):
        a=(l[s]==i).sum()[path]
        if a>25:print(' %d px2 box %d %d %d %d'%(a,s[1].start/S+X0,s[0].start/S+Y0,s[1].stop/S+X0,s[0].stop/S+Y0))
im=np.full(W.shape+(3,),255,np.uint8);im[W&F]=(200,200,200);im[W&~F]=(255,0,0);im[F&~W]=(0,0,255)
Image.fromarray(im).resize((1350,1770)).save('scratch/fl.png')
