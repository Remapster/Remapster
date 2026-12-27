import json
g=json.load(open('walkable.geojson'))
print({k:v for k,v in g.items() if k!='features'})
for f in g['features']:
    p=dict(f['properties']); q=f['geometry']
    cs=q['coordinates'] if q['type']=='MultiPolygon' else [q['coordinates']]
    ho=[len(c)-1 for c in cs]; xs=[a for c in cs for a in c[0]]
    print(str(p)[:260],q['type'],len(cs),'holes',ho[:3],min(x[0] for x in xs),min(x[1] for x in xs),max(x[0] for x in xs),max(x[1] for x in xs))
try:
    import numpy,PIL,shapely;print('libs ok')
except Exception as e:print(e)
try:
    import cv2,scipy;print('cv')
except Exception as e:print(e)
