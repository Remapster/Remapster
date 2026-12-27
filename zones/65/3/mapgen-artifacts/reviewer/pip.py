import json
d=json.load(open('walkable.geojson'))
def inr(p,r):
    x,y=p;c=False
    for i in range(len(r)):
        (a,b),(e,f)=r[i][:2],r[i-1][:2]
        if (b>y)!=(f>y) and x<(e-a)*(y-b)/(f-b)+a:c=not c
    return c
f=[f for f in d['features'] if f['properties']['piece']==0][0]
P=f['geometry']['coordinates']
for h in P[1:]: print('hole',len(h),[ [round(v) for v in q] for q in h][:60])
for p in [(835,972),(835,975),(840,979),(843,982),(848,985),(855,988),(800,1020),(862,986),(790,1030)]:
    print(p, inr(p,P[0]) and not any(inr(p,h) for h in P[1:]))
