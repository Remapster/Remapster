import json,sys
x0,y0,x1,y1=map(float,sys.argv[1:5])
d=json.load(open('stops.geojson'))
if len(sys.argv)>5: print({k:v for k,v in d.items() if k!='features'})
for f in d['features']:
    c=f['geometry']['coordinates']
    c=c if isinstance(c[0][0],(int,float)) else sum(c,[])
    if any(x0<=p[0]<=x1 and y0<=p[1]<=y1 for p in c):
        s=c[::max(1,len(c)//6)]
        print(f['properties'],[[round(v) for v in p[:2]] for p in s+[c[-1]]])
