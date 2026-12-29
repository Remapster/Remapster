import sys;sys.path.insert(0,'.')
import json,shapely
from shapely.geometry import shape,box
fs=json.load(open('walkable.geojson'))['features']
T=box(1244,1018,1384,1184)
for lv in(0,1):
    g=shapely.union_all([shape(q['geometry']).buffer(0) for q in fs if q['properties']['level']==lv]).intersection(T)
    ps=[p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon']
    hs=[shapely.Polygon(r) for p in ps for r in p.interiors]
    print('level',lv,'pieces',len(ps),'holes',len(hs),'points',sum(len(p.exterior.coords)+sum(len(r.coords) for r in p.interiors) for p in ps))
    for t in(.1,.15,.2,.25,.3,.4,.5):
        q=g.simplify(t);print(t,'points',shapely.get_num_coordinates(q),'sym diff px2',round(q.symmetric_difference(g).area,1), 'narrow lost', round(g.difference(q.buffer(.05)).area,2))
    print(sorted([round(h.area,1) for h in hs],reverse=True)[:60])
    # how narrow the holes and the necks are
    for r in(.2,.4,.6,1): print('opening',r,'pieces',len([1 for p in getattr(g.buffer(-r),'geoms',[g.buffer(-r)]) if p.area>.5]))
