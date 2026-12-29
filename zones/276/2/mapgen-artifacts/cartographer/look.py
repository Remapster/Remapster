import json
from shapely.geometry import shape, box
from shapely.ops import unary_union
d=json.load(open('walkable.geojson'))
U=unary_union([shape(f['geometry']).buffer(0) for f in d['features']])
def show(n,b,c):
    g=U.intersection(box(*b)).simplify(0.7)
    for p in getattr(g,'geoms',[g]):
        if p.area>50: print(n,[(round(x-c[0],1),round(y-c[1],1)) for x,y in p.exterior.coords])
show('chamber',(540,650,670,770),(604,712))
show('hall',(670,460,790,580),(732,520))
show('end',(480,590,540,650),(508,616))
show('square',(1115,455,1180,530),(1148,488))
show('stub',(990,895,1050,920),(1020,872))
show('W end',(515,915,560,955),(572,936))
show('S end1',(425,1270,460,1310),(444,1256))
show('S end2',(610,1460,660,1500),(636,1448))
show('E end',(1420,1300,1460,1340),(1404,1320))
