import re,numpy as np
from PIL import Image
from shapely.geometry import *
from shapely.ops import unary_union,substring,polygonize
from shapely import affinity
R=(0,0)
src=open('walls.svg').read()
T={}
for m in re.finditer(r'<path[^>]*?id="(wall-t\w+)"[^>]*?\sd="([^"]+)"',src):
    T[m[1][6:]]=[tuple(map(float,p)) for p in re.findall(r'(-?[\d.]+),(-?[\d.]+)',m[2])]
a=np.array(Image.open('heightmap.cavern.webp'))[...,3]>0
rows=[]
for y in range(2048):
    xs=np.flatnonzero(np.diff(np.r_[0,a[y].astype(int),0]))
    rows+=[box(x0,y,x1,y+1) for x0,x1 in zip(xs[::2],xs[1::2])]
mask=unary_union(rows)
print('mask',mask.geom_type,mask.bounds)
def r(i,rev=0): return T[i][::-1] if rev else T[i]
# traced region of the north-west half, going round
far=[]
nw=r('6d75a')[::-1]                         # NW tunnel N side -> ring -> north W side
nw+= [(878,570),(914,570)]+r('acef5')+r('3d9de')[0:]+[(1350,878),(1350,913)]
nw+= r('f4bd4',1)+r('0724e',1)+[(698,1297),(698,1262)]
nw+= r('ffb4c',1)+[(672,1037),(655,1022),(645,1008),(637,992),(630,980),(620,966),(620,954),(659,954)]
nw+= r('a784a')+[(622,698),(659,698)]
se=r('f625e')[::1]                          # E tunnel N side -> wedge -> ring rim
rim=[(1158,1055),(1155,1080),(1150,1105),(1140,1128),(1128,1140),(1110,1150),(1085,1157),(1060,1160)]
se+=[(1150,1060),(1120,1110),(1060,1150)]+r('0a917')+r('6d438',1)+[(878,1480),(915,1480)]+r('adde1')
se+=[(1134,1480),(1171,1480)]+r('c3cad')+r('65ea6')+[(1350,1170),(1350,1134)]
def clean(p,up=False):
    g=Polygon(p).buffer(0)
    if up:
        q=r('0724e');i,j=q.index((891,1097)),q.index((1155,939))
        g=g.union(LineString(q[i:j+1]).buffer(9))
    # rim of the north-west ring half and hidden strips: the seen rock decides
    g=g.intersection(mask)
    g=g.buffer(3,join_style=2).buffer(-6,join_style=2).buffer(3,join_style=2)
    if g.geom_type!='Polygon': g=max(g.geoms,key=lambda q:q.area)
    return Polygon(g.exterior)
A,B=clean(nw,True),clean(se)
if __name__=='__main__':
    print(A.area/10.24,B.area/10.24,A.bounds,B.bounds)
    from PIL import ImageDraw
    im=Image.fromarray((a*120).astype('uint8')).convert('RGB');im=im.crop((600,560,1370,1490)).resize((1540,1860))
    d=ImageDraw.Draw(im)
    for g,c in((A,'red'),(B,'yellow')):
        d.line([((x-600)*2,(y-560)*2) for x,y in g.simplify(1.2).exterior.coords],fill=c,width=2)
    im.save('scratch/build.png')
