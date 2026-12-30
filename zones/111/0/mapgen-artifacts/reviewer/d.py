import json
from shapely.geometry import shape
from shapely.ops import unary_union
import xml.etree.ElementTree as E,re
from shapely.geometry import LineString
fs=json.load(open('stops.geojson'))['features']
print([f['properties'] for f in fs if f['properties']['kind']=='unseen'][:3])
un=[(f,shape(f['geometry'])) for f in fs if f['properties']['kind']=='unseen']
both=[g for f,g in un if 'both' in str(f['properties'].get('stops'))]
print(len(both))
L=[]
for e in E.parse('drawing.svg').iter():
    if e.get('data-layer')=='walls' and e.get('d'):
        n=[float(x) for x in re.findall(r'-?\d+\.?\d*',e.get('d'))]
        L.append(LineString(list(zip(n[::2],n[1::2]))))
for f in fs:
    p=f['properties']
    if p['kind']=='drop':
        g=shape(f['geometry']); m=g.interpolate(.5,normalized=True)
        cov=lambda s,r:round(g.intersection(unary_union(s).buffer(r)).length/g.length,2)
        print([round(v) for v in m.coords[0]],p['fall'],p['way_back'],'both-wall within 3/6:',cov(both,3) if both else '-',cov(both,6) if both else '-','any 6:',cov([g for _,g in un],6),'line',round(min(l.distance(m) for l in L),1))
