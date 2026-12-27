import json,numpy as np,pickle
from PIL import Image,ImageDraw
from scipy import ndimage as nd
from shapely.geometry import shape,Polygon,LineString,box
from shapely.ops import unary_union
j=json.load(open('texturemap.cave.json'))
N=2048
tex=np.full((N,N,3),255,np.uint8)
for t in j['tiles']:
    im=Image.open(t['file']).convert('RGB').resize((t['w']//4,t['h']//4),Image.BOX)
    tex[t['y']//4:t['y']//4+t['h']//4,t['x']//4:t['x']//4+t['w']//4]=np.asarray(im)
g=nd.gaussian_filter(tex.astype(float),(1.2,1.2,0))
print('sample pond',g[1300,650],g[600,1000],'grass',g[1200,700],g[560,900])
# water is brown: green not over red by much, and dark
wat=(g.sum(2)<150)&(g[:,:,1]-g[:,:,0]<8)
B=np.zeros((N,N),bool)
for x0,y0,x1,y1 in [(505,1245,790,1442),(838,582,1036,820)]: B[y0:y1,x0:x1]=1
wat&=B
wat=nd.binary_closing(wat,iterations=4); wat=nd.binary_opening(wat,iterations=3)
wat=nd.binary_fill_holes(wat)&~nd.binary_opening(nd.binary_fill_holes(wat)&~wat,iterations=6)
lab,n=nd.label(wat); s=nd.sum(wat,lab,range(1,n+1)); print([round(v/10.24) for v in s])
wat=np.isin(lab,[i+1 for i,v in enumerate(s) if v>2500])
def rast(p):
    im=Image.new('1',(N,N)); d=ImageDraw.Draw(im)
    d.polygon([tuple(c) for c in p.exterior.coords],fill=1)
    for h in p.interiors: d.polygon([tuple(c) for c in h.coords],fill=0)
    return np.asarray(im).copy()
walk=np.zeros((N,N),bool)
for f in json.load(open('walkable.geojson'))['features']:
    p=shape(f['geometry'])
    for q in getattr(p,'geoms',[p]): walk|=rast(q)
np.savez_compressed('scratch/m.npz',wat=wat,walk=walk,tex=tex)
cov=np.abs(tex.astype(int)-[250,248,240]).sum(2)>30
Image.fromarray(np.dstack([walk*255,cov*255,wat*255]).astype(np.uint8)[384:1664,384:1536]).save('scratch/masks.png')
