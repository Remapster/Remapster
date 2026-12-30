import json
for f in ('features','barriers','stops'):
    for g in json.load(open(f+'.geojson'))['features']:
        s=json.dumps(g['geometry']['coordinates'])
        import re
        n=[float(x) for x in re.findall(r'-?\d+\.?\d*',s)]
        xs,ys=n[::2],n[1::2]
        for b in ((1340,712,1375,745),(1436,745,1472,775),(1290,405,1312,428)):
            if max(xs)>=b[0] and min(xs)<=b[2] and max(ys)>=b[1] and min(ys)<=b[3] and max(xs)-min(xs)<200: print(f,b,g['properties'],[min(xs),min(ys),max(xs),max(ys)])
