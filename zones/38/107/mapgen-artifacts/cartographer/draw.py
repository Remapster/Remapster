d="M415,1512 L441,1543 L470,1576 L511,1542 L525,1500 L547,1463 L619,1448 L639,1425 L679,1413 L713,1417 L778,1404 L823,1378 L853,1384 L896,1372 L922,1380 L946,1408 L978,1405 L1002,1421 L1055,1416 L1097,1404 L1143,1378 L1173,1384 L1216,1372 L1242,1380 L1267,1408 L1298,1405 L1318,1421 L1361,1423 L1390,1460 L1425,1498 L1470,1528 L1517,1554 L1550,1560 L1583,1545 L1648,1493 L1614,1449 L1535,1413 L1520,1341 L1497,1321 L1485,1281 L1489,1247 L1476,1182 L1450,1137 L1456,1107 L1444,1064 L1452,1038 L1480,1014 L1477,981 L1493,962 L1480,900 L1442,876 L1379,799 L1322,787 L1270,794 L1226,769 L1211,729 L1157,682 L1173,640 L1172,605 L1156,583 L1159,543 L1112,508 L1069,473 L1019,467 L976,484 L937,480 L896,520 L872,558 L863,600 L866,691 L831,745 L801,755 L755,803 L712,787 L652,800 L628,838 L588,872 L552,900 L543,961 L556,1026 L582,1071 L576,1101 L587,1148 L552,1195 L555,1226 L539,1246 L538,1288 L500,1322 L461,1354 L415,1419 L403,1465 Z"
p='out/drawing.svg';s=open(p).read()
g=f'''<g id="arena" data-name="Arena">
<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" d="{d}"/>
<path id="wall-1" class="rm-s-wall" data-layer="walls" d="{d}"/>
</g>
</svg>'''
open(p,'w').write(s.replace('</svg>',g))
import json
from shapely.geometry import Polygon,shape,LineString
P=Polygon([tuple(map(int,q.split(','))) for q in d.replace('M','').replace('L','').replace('Z','').split()])
print(P.is_valid,P.area/64)
for f in json.load(open('stops.geojson'))['features']:
    L=shape(f['geometry'])
    ds=[P.exterior.distance(shape({'type':'Point','coordinates':c}))for c in f['geometry']['coordinates']]
    if not P.contains(L) or max(ds)>22: print(f['geometry']['coordinates'][0],P.contains(L),round(max(ds)))
