import json
d=json.load(open('stops.geojson'))
for f in d['features']:
    p=f['properties'];c=f['geometry']['coordinates']
    if p.get('kind')=='drop' or any(805<=x<=850 and 1240<=y<=1280 or 625<x<660 and 1165<y<1205 or 850<x<880 and 880<y<915 or 732<x<835 and 1276<y<1346 or 1380<x<1412 and 855<y<885 for x,y in c): print(p,c)
