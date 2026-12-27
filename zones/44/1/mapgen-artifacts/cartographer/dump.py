import json
g=json.load(open('walkable.geojson'))
def rdp(p,e):
    if len(p)<3:return p
    (x1,y1),(x2,y2)=p[0],p[-1];L=((x2-x1)**2+(y2-y1)**2)**.5
    m,i=0,0
    for k in range(1,len(p)-1):
        x,y=p[k];d=abs((x2-x1)*(y1-y)-(x1-x)*(y2-y1))/L if L else ((x-x1)**2+(y-y1)**2)**.5
        if d>m:m,i=d,k
    return rdp(p[:i+1],e)[:-1]+rdp(p[i:],e) if m>e else [p[0],p[-1]]
for f in g['features']:
    G=f['geometry'];P=G['coordinates'] if G['type']=='MultiPolygon' else [G['coordinates']]
    print({k:v for k,v in f['properties'].items() if not isinstance(v,(list,dict))})
    for poly in P:
        for n,r in enumerate(poly):
            xs=[a[0] for a in r];ys=[a[1] for a in r]
            w,h=max(xs)-min(xs),max(ys)-min(ys)
            if n and max(w,h)<6: continue
            k=len(r)//2
            s=rdp(r[:k+1],1.2)[:-1]+rdp(r[k:],1.2)
            print('ring' if not n else ' hole',round(w),round(h),len(r),' '.join(f'{a[0]:.0f},{a[1]:.0f}' for a in s))
