import json
d=json.load(open('walkable.geojson'))
print(d['features'][0]['properties'])
B={'gate':(1234,505,1262,592),'west':(645,1345,702,1370),'south':(1060,1410,1082,1462),'xarc':(700,775,826,826),'nwstair':(746,878,758,904),'mid':(1003,1038,1013,1064)}
for f in d['features']:
    g=f['geometry']; P=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    pts=[p for q in P for p in q[0]]
    x=[p[0] for p in pts];y=[p[1] for p in pts]
    for k,b in B.items():
        if any(b[0]<=p[0]<=b[2] and b[1]<=p[1]<=b[3] for q in P for r in q for p in r):
            print(k,f['properties'],[round(v) for v in (min(x),min(y),max(x),max(y))])
