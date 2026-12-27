import json
from shapely.geometry import shape,Polygon,box
from shapely.ops import unary_union
g=json.load(open('walkable.geojson'))
L0=unary_union([shape(f['geometry']).buffer(0) for f in g['features'] if f['properties']['level']==0])
big=max(L0.geoms,key=lambda p:p.area)
# the water, put back in, so that the rock wall is one line; cut out again by hand
W=[Polygon([(760,1120),(790,1140),(825,1125),(850,1150),(832,1180),(819,1200),(806,1196),(805,1180),(806,1172),(810,1168),(816,1166),(812,1159),(806,1158),(802,1164),(798,1170),(797,1171),(791,1177),(786,1179),(785,1184),(775,1187),(772,1191),(768,1194),(765,1202),(760,1203)]),
   box(800,1205,848,1232),box(800,1253,848,1303),box(1121,1129,1166,1175)]
S=unary_union([big]+W)
def clean(S,r=1.3,tol=1.35):
    S=S.buffer(-r,join_style=2).buffer(2*r,join_style=2).buffer(-r,join_style=2)
    if S.geom_type!='Polygon': S=max(S.geoms,key=lambda p:p.area)
    S=S.simplify(tol)
    R=lambda c:[(round(x),round(y)) for x,y in c]
    def dd(c):
        o=[c[0]]
        for p in c[1:]:
            if p!=o[-1]: o.append(p)
        return o
    return dd(R(S.exterior.coords)),[dd(R(i.coords)) for i in S.interiors if Polygon(i).area/2.56>9]
if __name__=='__main__':
    e,i=clean(S); print(len(e),*['%d,%d'%p for p in e]); 
    for r in i: print(len(r),*['%d,%d'%p for p in r])
