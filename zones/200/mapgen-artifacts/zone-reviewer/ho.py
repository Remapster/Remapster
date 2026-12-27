import json,re
def inside(x,y,r):
    c=False
    for (a,b),(d,e) in zip(r,r[1:]+r[:1]):
        if (b>y)!=(e>y) and x<(d-a)*(y-b)/(e-b)+a: c=not c
    return c
polys=[f['geometry']['coordinates'] for f in json.load(open('maps/16/walkable.geojson'))['features']]
off={'1':(1472,1472),'2':(1152,1344)}
for m,(bx,by) in off.items():
    n=0
    for l in open(f'maps/{m}/drawing.svg'):
        if 'data-hole' in l:
            p=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',re.search(r' d="([^"]*)"',l)[1])]
            x=sum(a for a,b in p)/len(p)-bx+1408; y=sum(b for a,b in p)/len(p)-by+1344
            ok=any(inside(x,y,P[0]) and not any(inside(x,y,h) for h in P[1:]) for P in polys); n+=1
            if not ok: print(m,re.search('id="([^"]*)',l)[1],'not over floor at 16:',round(x),round(y))
    print(m,n,'holes checked')
