import json,re
from shapely.geometry import shape,box
from shapely.ops import unary_union
import xml.etree.ElementTree as ET
t=ET.parse('drawing.svg').getroot()
for e in t.iter():
    i=e.get('id','')
    if re.match(r'floor-\d',i) or i.startswith('wall-') : print(i,e.get('class'),e.get('d') or e.get('points'))
g=json.load(open('walkable.geojson'))
print(g.keys(),[ (f['properties']) for f in g['features']][:4])
