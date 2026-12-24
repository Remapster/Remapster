import json
from shapely.geometry import shape,box
from shapely.ops import unary_union
d=json.load(open('walkable.geojson'));print(d.keys(), d['features'][0]['properties'])
fs=[(f['properties'],shape(f['geometry']).buffer(0)) for f in d['features']]
print(fs[0][1].bounds)
u=unary_union([g for p,g in fs])
for n,b in dict(cW1=(845,1150,863,1180),cW2=(845,1250,863,1282),gE1=(1313,1150,1335,1180),gE2=(1313,1250,1335,1282),sN=(890,1355,930,1375),sW=(845,1405,863,1440),sE1=(1057,1405,1075,1440),sE2=(1057,1508,1075,1540),uS=(1250,1057,1285,1075),rampN=(905,737,953,773),rampW=(737,905,773,953),nx=(850,690,890,729),wx=(690,850,729,890),ex=(1454,940,1530,1040),res=(1200,1313,1235,1390),pit=(1458,646,1572,762),fence=(1430,900,1452,1010)).items():
    g=u.intersection(box(*b)); print(n,g.bounds,round(g.area), g.simplify(1.5).wkt[:330])
