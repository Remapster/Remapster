import json,sys
sys.argv=[0,'x']
exec(open('scratch/in.py').read().split('P=')[0])
def load(fn):
    o=[]
    for f in json.load(open(fn))['features']:
        g=f['geometry']; o+= g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    return o
R=load('reachable.geojson')
def hit(x,y): return any(inside(c[0],x,y) and not any(inside(h,x,y) for h in c[1:]) for c in R)
import re
ds=open('decor.svg').read()
for w in ['central','south-west','south-east']:
    d=re.search(r'id="water\.%s"[^>]* d="([^"]+)"'%w,ds).group(1)
    P=[tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',d)]
    xs=[p[0] for p in P]; ys=[p[1] for p in P]; n=m=0
    print(w)
    for y in range(int(min(ys)),int(max(ys))+1,3):
        r=''
        for x in range(int(min(xs)),int(max(xs))+1,3):
            if inside(P,x,y):
                n+=1; h=hit(x,y); m+=h; r+='#' if h else '.'
            else: r+=' '
        print(y,r)
    print(m,'of',n,'reachable; px2',m*9,'yalm2',m*9/10.24)
