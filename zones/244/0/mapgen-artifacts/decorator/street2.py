import re,math
exec(open('scratch/street.py').read().split("for typ,L,W")[0].replace('<260','<900'))
from shapely.geometry import MultiPolygon
d=re.search(r'id="floor-1"[^>]* d="([^"]*)"',open('drawing.svg').read())[1]
rings=[[tuple(map(float,q.split(','))) for q in re.findall(r'[-\d.]+,[-\d.]+',r)] for r in d.split('M') if r.strip()]
F=Polygon(rings[0],rings[1:]).buffer(0)
f3=re.search(r'id="floor-3"[^>]* d="([^"]*)"',open('drawing.svg').read())[1]
F=F.union(Polygon([tuple(map(float,q.split(','))) for q in re.findall(r'[-\d.]+,[-\d.]+',f3)]).buffer(0)).buffer(.5)
print('floor',F.bounds)
from shapely.strtree import STRtree
def scan(L,W,mn,X=(740,1110),Y=(660,1260),st=4,rots=range(0,180,5)):
    r=[]
    for rot in rots:
        rr=rot if rot<=90 else rot-180
        for x in range(*X,st):
            for y in range(*Y,st):
                b=rotate(box(x-L/2,y-W/2,x+L/2,y+W/2),rr,origin=(x,y))
                if not F.contains(b):continue
                c=H.distance(b)
                if c>=mn:r.append((round(math.hypot(x-902,y-1003)),rr,x,y,round(c,1),round(S.intersection(b).length)))
    return sorted(r)
for typ,L,W in(('place',205,38),('region',183,34),('place ink',199,33),('region ink',177,29.5),('door',150,28)):
    a=scan(L,W,.01);print(typ,len(a),a[:4],'>=3',[q for q in a if q[4]>=3][:4])
# longest box in the printed street
for W in(28,30,34,38):
    for L in range(210,120,-3):
        a=scan(L,W,.5,(820,960),(840,1130),3,range(48,72,2))
        if a:print('W',W,'longest',L,a[:3]);break
