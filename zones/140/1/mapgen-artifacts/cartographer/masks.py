import json
from shapely.geometry import shape,Polygon,MultiPolygon,box
from shapely.ops import unary_union
d=json.load(open('walkable.geojson'))
P={f['properties']['piece']:shape(f['geometry']).buffer(0) for f in d['features']}
def nice(g,r=2.0,tol=1.2,mina=60):
    g=g.buffer(r,join_style=1).buffer(-2*r,join_style=1).buffer(r,join_style=1)
    gs=list(g.geoms) if hasattr(g,'geoms') else [g]
    out=[]
    for q in gs:
        if q.area<mina: continue
        q=Polygon(q.exterior,[h for h in q.interiors if Polygon(h).area>mina])
        out.append(q.simplify(tol))
    return out
def show(name,gs):
    for q in gs:
        print('##',name,'area',round(q.area),[round(v) for v in q.bounds])
        for i,r in enumerate([q.exterior,*q.interiors]):
            print('  ','hole' if i else 'ext',len(r.coords),' '.join(f'{round(x)},{round(y)}' for x,y in r.coords[:-1]))
if __name__=='__main__':
    show('ground',nice(P[0],1.5))
    show('plateau',nice(unary_union([P[i] for i in(1,2,7,11,19,21)]),1.5))
    show('path',nice(unary_union([P[4],P[18]]),1.5))
    show('top',nice(unary_union([P[6]]),1.5))
    show('fort',nice(unary_union([P[9],P[24],P[1].intersection(box(1050,1030,1140,1070))]),1))
    show('east',nice(P[3],1))
    for i in (5,8,13,15,16,20):show(f'strip{i}',nice(P[i],.6))
