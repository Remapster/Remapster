import json
d=json.load(open('walkable.geojson'))
for box in [(1000,700,1045,775),(700,1000,775,1050),(1280,1000,1350,1050),(880,1290,915,1350),(700,750,740,785)]:
    print(box)
    for f in d['features']:
        g=f['geometry']; ps=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
        for p in ps:
            xs=[q[0] for q in p[0]]; ys=[q[1] for q in p[0]]
            inb=[q for q in p[0] if box[0]<=q[0]<=box[2] and box[1]<=q[1]<=box[3]]
            if inb: print({k:v for k,v in f['properties'].items() if not isinstance(v,(list,dict))}, [round(v) for v in (min(xs),min(ys),max(xs),max(ys))], [[round(a) for a in q[:2]] for q in inb][:14])
