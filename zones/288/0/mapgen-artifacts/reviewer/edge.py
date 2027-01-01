import json,re
from shapely.geometry import shape
from shapely.ops import unary_union
import xml.etree.ElementTree as ET
d=json.load(open('reachable.geojson'));print(d['features'][0]['properties'],len(d['features']))
import collections
print(collections.Counter(str({k:v for k,v in f['properties'].items() if k in('reach','doubtful','level','state','kind')}) for f in d['features']))
t=open('drawing.svg').read()
for m in re.findall(r'<[^>]*id="floor-[123]"[^>]*>',t): print(m[:400])
