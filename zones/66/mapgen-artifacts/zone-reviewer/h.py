import json,re,math
def area(r): return sum(r[i][0]*r[i-1][1]-r[i-1][0]*r[i][1] for i in range(len(r)))/2
def pip(p,r):
    x,y=p;c=False
    for i in range(len(r)):
        (a,b),(d,e)=r[i][:2],r[i-1][:2]
        if (b>y)!=(e>y) and x<(d-a)*(y-b)/(e-b)+a:c=not c
    return c
for m in range(1,11):
    g=json.load(open(f'maps/{m}/walkable.geojson'))
    if m==1: print({k:v for k,v in g.items() if k!='features'}, g['features'][0]['properties'])
    out=[]
    for f in g['features']:
        G=f['geometry'];ps=G['coordinates'] if G['type']=='MultiPolygon' else [G['coordinates']]
        for p in ps:
            for h in p[1:]:
                A=abs(area(h))
                if 6<A<150:
                    xs=[q[0] for q in h];ys=[q[1] for q in h]
                    out.append((round(sum(xs)/len(xs)),round(sum(ys)/len(ys)),round(A),round(max(xs)-min(xs)),round(max(ys)-min(ys)),len(h)))
            if m in(2,6):
                for q in ([(808,1048),(800,1060),(800,1030),(748,995)] if m==2 else [(866,1108),(866,1125),(866,1090)]):
                    if pip(q,p[0]): print(m,q,f['properties'],len(p[0]),round(abs(area(p[0]))))
    print(m,out)
