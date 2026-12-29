import json
d=json.load(open('walkable.geojson'))
for f in d['features']:
    g=f['geometry']; ps=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
    for p in ps:
        for r in p:
            a=abs(sum(x0*y1-x1*y0 for (x0,y0),(x1,y1) in zip(r,r[1:]+r[:1])))/2/2.56
            print(f.get('properties'),len(r),'area yalm2',round(a,1))
            print(' '.join(f'{round(x)},{round(y)}' for x,y in r))
