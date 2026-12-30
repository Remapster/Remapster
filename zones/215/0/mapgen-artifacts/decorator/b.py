from h2 import *
print('k',k,o,Z.shape,'nan',np.isnan(Z).sum())
for n in TK:
    m=shapely.contains_xy(F[n],u,v); z=Z[m]; z=z[np.isfinite(z)]
    print(n,m.sum(),len(z),np.round(np.percentile(z,[0,10,50,90,100]),1) if len(z) else '')
w=json.load(open('walkable.geojson')); print(w.keys(),len(w['features'])); f=w['features'][0]; print(f['properties'],f['geometry']['type'],str(f['geometry'])[:200])
from shapely.geometry import box
B=box(1240,1014,1388,1188)
hole=[p for p in B.difference(G).geoms]
hole.sort(key=lambda p:-p.area)
print('holes',[([round(x,1) for x in p.bounds],round(p.area,1)) for p in hole[:6]])
H=hole[0]; print('hole - faces - tor',H.difference(poly(C['cliff-faces'][1])).difference(tor).area,'tor outside hole',tor.difference(H).area)
from shapely import make_valid
