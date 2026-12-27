import json
from shapely.geometry import shape
g=json.load(open('walkable.geojson'))['features']
for i,t in ((0,1.3),(1,1.3),(2,.4)):
    s=shape(g[i]['geometry']).simplify(t); print(i,len(s.exterior.coords)); print(' '.join('%d,%d'%(round(x),round(y)) for x,y in s.exterior.coords))
    for h in s.interiors: print('hole',[round(v) for v in shape({'type':'Polygon','coordinates':[h.coords]}).bounds])
