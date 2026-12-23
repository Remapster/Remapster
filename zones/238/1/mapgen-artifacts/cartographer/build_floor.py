# Build the level-0 floor from walkable.geojson; prints an SVG path d.
import json,sys
from shapely.geometry import shape, Polygon, MultiPolygon
from shapely.ops import unary_union
d=json.load(open('walkable.geojson'))
parts=[]
for f in d['features']:
    p=f['properties']
    if p['level']==0 or p['kind']=='interior':
        parts.append(shape(f['geometry']).buffer(0))
    if p['kind']=='interior':
        parts.append(shape(f['geometry']).convex_hull.buffer(1))
u=unary_union(parts).buffer(1.0).buffer(-1.0)
from shapely.geometry import Point, box
FILL=[(620,1055),(560,1080),(890,920),(1486,830),(1588,1195)]
def fillpts(g):
    out=[]
    for p in (g.geoms if hasattr(g,'geoms') else [g]):
        keep=[h for h in p.interiors if not any(Polygon(h).contains(Point(q)) for q in FILL)]
        out.append(Polygon(p.exterior,keep))
    return unary_union(out)
u=fillpts(u)
cut=box(1210,1437,1600,1600).difference(box(1460,1300,1486,1517))
u=u.difference(cut)
u=unary_union([u,box(1372,1405,1572,1437)])
# the Optistery's twin buildings, whole, and the grass terrace west of the west one
from shapely.geometry import LineString as _LS
def _stad(x,y0,y1,r): return _LS([(x,y0+r),(x,y1-r)]).buffer(r,quad_segs=4)
u=unary_union([u,_stad(777.5,903,1020,25.5),_stad(887.5,903,1020,25.5),
  Polygon([(734,1018),(734,926),(745,910),(760,903),(778,903),(778,1018)])])
# the Aurastery's inner L-shaped pool (game map: water), with the thin kerb between it and the outer pond
u=u.difference(Polygon([(1270,776),(1325,776),(1336,787),(1345,787),(1345,848),(1421,848),(1421,868),(1400,868),(1400,900),(1270,900)]))
MINHOLE=float(sys.argv[1]) if len(sys.argv)>1 else 700
def clean(p):
    holes=[h for h in p.interiors if Polygon(h).area>=MINHOLE]
    return Polygon(p.exterior,holes)
from shapely.geometry.polygon import orient
polys=[orient(clean(p)) for p in (u.geoms if hasattr(u,'geoms') else [u]) if p.area>200]
m=MultiPolygon(polys).simplify(1.2)
m=MultiPolygon([orient(p) for p in (m.geoms if hasattr(m,'geoms') else [m])])
def ring(c):
    pts=[(round(x),round(y)) for x,y in c.coords[:-1]]
    out=[]
    for q in pts:
        if not out or out[-1]!=q: out.append(q)
    return 'M'+' L'.join(f'{x},{y}' for x,y in out)+' Z'
ds=[]
for p in (m.geoms if hasattr(m,'geoms') else [m]):
    ds.append(ring(p.exterior)); ds+= [ring(h) for h in p.interiors]
    print(round(p.area),[round(v) for v in p.bounds],len(p.interiors),file=sys.stderr)
print(' '.join(ds))
import pickle; pickle.dump(m,open('scratch/floor.pkl','wb'))
for p in (m.geoms if hasattr(m,'geoms') else [m]):
    for i,h in enumerate(sorted(p.interiors,key=lambda h:-Polygon(h).area)):
        print('hole',i,round(Polygon(h).area),[round(v) for v in Polygon(h).bounds],file=sys.stderr)
