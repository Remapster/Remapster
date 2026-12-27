import json
def rdp(p,t):
    if len(p)<3: return p
    (ax,ay),(bx,by)=p[0],p[-1]
    dx,dy=bx-ax,by-ay; L=(dx*dx+dy*dy)**.5
    best,bi=-1,0
    for i,(x,y) in enumerate(p[1:-1],1):
        d=abs((x-ax)*dy-(y-ay)*dx)/L if L else ((x-ax)**2+(y-ay)**2)**.5
        if d>best: best,bi=d,i
    if best<=t: return [p[0],p[-1]]
    return rdp(p[:bi+1],t)[:-1]+rdp(p[bi:],t)
g=json.load(open('walkable.geojson'))
for f in g['features']:
    if f['properties']['level']: continue
    print('PIECE',f['properties'])
    for k,r in enumerate(f['geometry']['coordinates']):
        r=[tuple(q[:2]) for q in r]
        xs=[q[0] for q in r]; ys=[q[1] for q in r]
        print('ring',k,'box',round(min(xs)),round(min(ys)),round(max(xs)),round(max(ys)))
        if k==0 or max(xs)-min(xs)>25:
            m=len(r)//2
            s=rdp(r[:m+1],1.5)[:-1]+rdp(r[m:],1.5)
            print(len(s),' '.join('%d,%d'%(round(x),round(y)) for x,y in s))
