import json
def load(f):
    out=[]
    for x in json.load(open(f))['features']:
        g=x['geometry']
        if g['type']=='Polygon': out.append((x.get('properties'),g['coordinates']))
        if g['type']=='MultiPolygon': out+= [(x.get('properties'),c) for c in g['coordinates']]
    return out
def inr(p,r):
    c=False
    for i in range(len(r)):
        a,b=r[i],r[i-1]
        if (a[1]>p[1])!=(b[1]>p[1]) and p[0]<(b[0]-a[0])*(p[1]-a[1])/(b[1]-a[1])+a[0]: c=not c
    return c
B={'b1':(953,678,982,719),'b4':(1153,810,1186,833),'b2':(988,938,1022,962),'b5':(1259,936,1286,970),'b3':(935,1068,976,1094),
'rockN':(1033,735,1047,752),'rockM':(1120,921,1138,938),'rSW':(1036,995,1051,1009),'rSE':(1230,1036,1247,1051),'hump':(994,806,1014,826),'pil':(914,865,926,877),'pil2':(1058,915,1070,927)}
for f in ('walkable.geojson','reachable.geojson'):
    P=load(f); print(f,len(P))
    for n,b in B.items():
        print(n); 
        for y in range(b[1],b[3]+1,2):
            print('  ',''.join('#' if any(inr((x+.5,y+.5),r[0]) and not any(inr((x+.5,y+.5),h) for h in r[1:]) for _,r in P) else '.' for x in range(b[0],b[2]+1)))
