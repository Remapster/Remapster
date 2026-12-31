import json,math
d=json.load(open('walkable.geojson'))
def dp(p,e):
    if len(p)<3: return p
    a,b=p[0],p[-1]; L=math.hypot(b[0]-a[0],b[1]-a[1])
    m=0;i=0
    for k in range(1,len(p)-1):
        q=p[k]
        D=abs((b[0]-a[0])*(a[1]-q[1])-(a[0]-q[0])*(b[1]-a[1]))/L if L else math.hypot(q[0]-a[0],q[1]-a[1])
        if D>m: m=D;i=k
    return dp(p[:i+1],e)[:-1]+dp(p[i:],e) if m>e else [a,b]
for f in d['features']:
    print({k:v for k,v in f['properties'].items() if k!='h'})
    g=f['geometry']; P=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    for p in P:
        for r in p:
            h=len(r)//2
            print(len(r),[(round(x),round(y)) for x,y in dp(r[:h+1],1.2)[:-1]+dp(r[h:],1.2)])
