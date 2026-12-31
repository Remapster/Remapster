# floor outside/inside the drawn line: walk from line outward, report slope of walkable strip
import json,re,math
src=open('drawing.svg').read()
m=re.search(r'id="floor-1"[^>]* d="([^"]+)"',src).group(1)
P=[tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',m)]
W=json.load(open('walkable.geojson'))['features'][0]['geometry']['coordinates']
def inp(x,y,rings):
    c=False
    for r in rings:
        for (a,b),(e,f) in zip(r,r[1:]+r[:1]):
            if (b>y)!=(f>y) and x<(e-a)*(y-b)/(f-b)+a: c=not c
    return c
# area of walkable outside floor-1, clustered on 6px grid
S=4;cells=set()
for i in range(1000//1*0,0):pass
for x in range(700,1700,S):
    for y in range(530,1500,S):
        if inp(x+.5,y+.5,W) and not inp(x+.5,y+.5,[P]): cells.add((x,y))
seen=set()
for c in sorted(cells):
    if c in seen: continue
    st=[c];seen.add(c);g=[]
    while st:
        x,y=st.pop();g.append((x,y))
        for d in((S,0),(-S,0),(0,S),(0,-S)):
            n=(x+d[0],y+d[1])
            if n in cells and n not in seen: seen.add(n);st.append(n)
    if len(g)>=12:
        xs=[a for a,b in g];ys=[b for a,b in g]
        print('outside drawn floor',min(xs),min(ys),max(xs),max(ys),'yalm2',round(len(g)*S*S/10.4**2,1))
