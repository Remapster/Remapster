import json
def inr(p,r):
    x,y=p;c=False
    for i in range(len(r)):
        a,b=r[i],r[i-1]
        if (a[1]>y)!=(b[1]>y) and x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0]: c=not c
    return c
P={'base-nw mid':(696,976),'base-nw hyp':(708,986),'base-nw pillar':(686,966),'base-se mid':(792,1072),'round ring':(1064,1012),'round ring e':(1075,1024),'round pillar':(1064,1024),'support':(1074,1007),'g4 pillar':(868,508),'j8 pillar':(1348,988),'g12 pillar':(868,1468),'open floor':(744,900)}
for f in ('walkable','reachable'):
    d=json.load(open(f+'.geojson'))
    for n,p in P.items():
        h=[]
        for F in d['features']:
            g=F['geometry'];ps=[g['coordinates']] if g['type']=='Polygon' else g['coordinates'] if g['type']=='MultiPolygon' else []
            if any(inr(p,q[0]) and not any(inr(p,k) for k in q[1:]) for q in ps): h.append({k:v for k,v in F['properties'].items() if not isinstance(v,(list,dict))})
        print(f,n,str(h)[:200])
