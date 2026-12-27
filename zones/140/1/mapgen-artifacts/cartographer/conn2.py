import json
from shapely.geometry import shape,Point,box
d=json.load(open('walkable.geojson'))
g=[shape(f['geometry']).buffer(0) for f in d['features']]
p=max(g,key=lambda q:q.area).difference(box(940,850,1100,950))
def con(q,a,b):
    parts=list(q.geoms) if hasattr(q,'geoms') else [q]
    f=lambda x:next((i for i,z in enumerate(parts) if z.contains(Point(x))),None)
    return f(a) is not None and f(a)==f(b)
W=(860,930);G=(1020,1050)
for e in (0,.5,1,1.5,2): print('erode',e,con(p.buffer(-e),W,G))
for x in range(886,1000,4):
    pass
cuts={'ledge end 972-984':box(972,970,984,986),'mid 936-950':box(936,974,950,986),'930-972 bank':box(950,976,972,992),'river west 890-930':box(886,978,932,994),'plank1':box(843,983,860,1004),'plank2':box(1213,1107,1224,1130),'landing':box(846,966,884,990)}
for k,c in cuts.items(): print('cut',k,con(p.difference(c),W,G))
q=p.intersection(box(930,970,1000,992))
for z in getattr(q,'geoms',[q]): print([round(v,1) for v in z.bounds],round(z.area,1))
