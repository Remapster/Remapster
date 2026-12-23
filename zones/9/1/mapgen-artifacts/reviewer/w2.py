import json
from shapely.geometry import shape,Point,LineString
from shapely.ops import unary_union
g=json.load(open('walkable.geojson'))
L=[(f['properties'],shape(f['geometry']).buffer(0)) for f in g['features']]
hall=[s for p,s in L if p['level']==1]; big=max(hall,key=lambda s:s.area)
print('holes',[([round(v) for v in __import__("shapely").geometry.Polygon(i).bounds]) for i in big.interiors])
main=[s for p,s in L if p['level']==0][0]; ring=[s for p,s in L if p['piece']==8][0]
print('big-main dist',big.distance(main),'big-ring',big.distance(ring))
for n,p in dict(gapE=(1068,1010),gapS=(1024,1066),gapW=(980,1024),gapNE=(1050,1000),nw=(985,975),ne=(1060,975),se=(1070,1052),sw=(978,1055),bridge=(1024,990),slotW=(1010,985)).items():
    print(n,[(q['level'],q['piece'],q['h']) for q,s in L if s.contains(Point(p))])
