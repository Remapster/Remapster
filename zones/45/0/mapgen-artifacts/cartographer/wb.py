import json
from shapely.geometry import shape,box
from shapely.ops import unary_union,linemerge
w=unary_union([shape(x['geometry']).buffer(0) for x in json.load(open('walkable.geojson'))['features']])
w=w.buffer(2).buffer(-4).buffer(2)
b=w.boundary
for n,bx in dict(north=(775,495,890,600),east=(1215,985,1265,1075),east2=(1165,1060,1265,1135),south=(940,1540,1010,1612),west=(655,655,690,690),k5=(1345,575,1390,622)).items():
    g=b.intersection(box(*bx)); g=linemerge(g) if g.geom_type!='LineString' else g
    print(n)
    for l in getattr(g,'geoms',[g]):
        if l.length>12: print('  ',' '.join('%d,%d'%(round(x),round(y)) for x,y in l.simplify(1.2).coords))
