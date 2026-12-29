import json
from shapely.geometry import shape,Point
from shapely.ops import unary_union
import xml.etree.ElementTree as E
W={}
for m in range(1,19):
    W[m]=[(f['properties'],shape(f['geometry']).buffer(0)) for f in json.load(open(f'maps/{m}/walkable.geojson'))['features']]
def at(m,x,y): return [(p.get('level'),p.get('h'),p.get('kind'),p.get('piece')) for p,g in W[m] if g.distance(Point(x,y))<1]
print('mounds',{k:at(*k) for k in[(3,1090,1036),(3,1090,1076),(5,960,972),(5,960,1010),(7,976,960),(7,1010,960),(3,1090,1003),(5,955,942),(7,940,955)]})
for m,pts in {1:[(858,986),(932,1048),(804,1048)],2:[(864,1113),(935,1180),(794,1190),(870,1254)],8:[(1062,985)],10:[(1052,922),(1060,1061)],12:[(1000,1063)],13:[(1055,860)],14:[(1048,922),(1126,985),(1058,1062)],16:[(1050,985),(1126,1045)],18:[(985,922),(1062,985),(924,995),(1000,1063)]}.items():
    print('niche',m,[(p,at(m,*p)) for p in pts])
import re
# heights sampled
def hm(m): 
    import glob;return sorted(glob.glob(f'maps/{m}/heightmap.*.json'))
print(hm(1)); j=json.load(open(hm(1)[0])); print({k:(str(v)[:150]) for k,v in j.items()})
P=json.load(open('passages.json'))['passages']
for p in P:
    print(p['maps'],p['kind'],{k:at(int(k),*v)!=[] for k,v in p['px'].items()},p['at'][2])
