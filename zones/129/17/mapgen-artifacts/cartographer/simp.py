import json,math
d=json.load(open('walkable.geojson'))
def rdp(p,t):
    if len(p)<3:return p
    a,b=p[0],p[-1];L=math.hypot(b[0]-a[0],b[1]-a[1]) or 1e-9
    ds=[(abs((b[0]-a[0])*(a[1]-q[1])-(a[0]-q[0])*(b[1]-a[1]))/L if L>1e-6 else math.dist(a,q)) for q in p]
    i=max(range(len(p)),key=ds.__getitem__)
    return rdp(p[:i+1],t)[:-1]+rdp(p[i:],t) if ds[i]>t else [a,b]
for r in d['features'][0]['geometry']['coordinates']:
    k=max(range(len(r)),key=lambda i:math.dist(r[0],r[i]))
    s=rdp(r[:k+1],1.1)[:-1]+rdp(r[k:],1.1)
    print(len(s),' '.join('%d,%d'%(round(x),round(y)) for x,y in s))
