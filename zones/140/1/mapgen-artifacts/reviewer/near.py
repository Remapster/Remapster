import json,sys
x0,y0,x1,y1=map(float,sys.argv[1:5])
def flat(c):
    if isinstance(c[0],(int,float)): yield c
    else:
        for k in c: yield from flat(k)
for f in json.load(open('stops.geojson'))['features']:
    p=[q for q in flat(f['geometry']['coordinates'])]
    if any(x0<=q[0]<=x1 and y0<=q[1]<=y1 for q in p):
        print(f['properties'],[[round(v) for v in q] for q in p][:14])
