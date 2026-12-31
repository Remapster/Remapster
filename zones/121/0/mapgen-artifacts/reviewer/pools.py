import json
from shapely.geometry import shape,Point,box
pts={'F-8':(714,975),'G-9':(882,1163),'H-11':(1007,1355),'E-8':(652,1039),'G-8':(910,1037),'G-10':(908,1262),'I-10':(1201,1232)}
for f in ['stops','reachable','features','walkable','barriers']:
    d=json.load(open(f+'.geojson'))
    print('##',f,len(d['features']), {k:v for k,v in d.items() if k not in('features','type')} if f=='stops' else '')
    for n,(x,y) in pts.items():
        b=box(x-9,y-9,x+9,y+9)
        for ft in d['features']:
            if not ft['geometry']: continue
            g=shape(ft['geometry'])
            if g.intersects(b): print(n,json.dumps(ft['properties'])[:260],g.geom_type,'bounds',[round(v) for v in g.intersection(b).bounds], 'covers' if g.covers(Point(x,y)) else '')
