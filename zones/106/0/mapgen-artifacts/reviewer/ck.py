import json
d=json.load(open('reachable.geojson'))
def bb(c):
    r=c
    return min(p[0] for p in r),min(p[1] for p in r),max(p[0] for p in r),max(p[1] for p in r)
print(d['features'][0]['properties'],len(d['features']))
for f in d['features']:
    g=f['geometry']; P=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
    for p in P:
        x0,y0,x1,y1=bb(p[0])
        if x0>=1205 and x1<=1300 and y0>=1035 and y1<=1200 and (x1-x0)*(y1-y0)>4: print(f['properties'],[round(v) for v in(x0,y0,x1,y1)])
