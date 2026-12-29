import re,shapely
from shapely.geometry import *
from shapely.ops import unary_union
p='out/drawing.svg';s=open(p).read()
def tag(i): return re.search(rf'<path id="{re.escape(i)}"[^>]*/>',s)[0]
def rings(d): return [[tuple(map(float,a.split(','))) for a in re.findall(r'-?[\d.]+,-?[\d.]+',z)] for z in d.split('M')[1:]]
def poly(i):
    r=rings(re.search(r' d="([^"]+)"',tag(i))[1]);return Polygon(r[0],r[1:])
n=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.')
def d(g): return ' '.join('M'+' L'.join(f'{n(x)},{n(y)}' for x,y in r.coords[:-1])+' Z' for r in[g.exterior,*g.interiors])
def setd(i,g):
    global s;t=tag(i);s=s.replace(t,re.sub(r' d="[^"]+"',f' d="{d(g)}"',t))
new=[]
for a,b,br in(('wall-525','wall-530',[(1385,994),(1383,1000),(1384,1002),(1388,1002),(1389,997)]),('wall-568','wall-584',[(1221,1037),(1218,1040),(1218,1045),(1220,1047),(1225,1047),(1225,1039)])):
    A,B=poly(a),poly(b);print(a,b,A.is_valid,B.is_valid,A.distance(B));u=unary_union([A,B,Polygon(br)]);print(u.geom_type,[(round(Polygon(r).area,1),[round(v) for v in Polygon(r).bounds]) for r in u.interiors])
