import json
g=json.load(open('walkable.geojson'))
R={'44':(274,206,294,230),'34':(303.9,303,326,327),'210':(238.5,281,262,305),'201':(185,271,209,295),'49':(217,186,239.9,208.9),'50':(239.9,175,263,198),'35s':(338,198,366,225),'spiral':(240,240,271,272)}
def bx(f):
    P=[]
    def w(c):
        if isinstance(c[0],(int,float)):P.append(c)
        else:
            for x in c:w(x)
    w(f['geometry']['coordinates']);return [round(v,1) for v in(min(p[0] for p in P),min(p[1] for p in P),max(p[0] for p in P),max(p[1] for p in P))]
rest=[]
seen=set()
for n,(a,b,c,d) in R.items():
    print('##',n)
    for f in g['features']:
        q=bx(f);p=f['properties']
        if p['level'] and a<=(q[0]+q[2])/2<=c and b<=(q[1]+q[3])/2<=d: print(p['piece'],p['h'],q);seen.add(p['piece'])
print('## rest')
for f in g['features']:
    p=f['properties']
    if p['level'] and p['piece'] not in seen: print(p['piece'],p['h'],bx(f))
