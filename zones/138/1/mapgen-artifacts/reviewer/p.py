import json,re
m=json.load(open('heightmap.L0.json')); print(str(m)[:900])
b=json.load(open('barriers.geojson'))
for f in b['features']:
    c=f['geometry']['coordinates']; s=json.dumps(c); n=[float(x) for x in re.findall(r'-?[\d.]+',s)]
    xs,ys=n[::2],n[1::2]
    if max(xs)>784 and min(xs)<812 and (min(ys)<880 or max(ys)>1100): print(f['properties'],s[:400])
