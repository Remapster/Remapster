import re,xml.etree.ElementTree as E,sys
from shapely.geometry import LineString,box
from shapely.ops import unary_union
t=E.parse('drawing.svg').getroot()
L=[]
def walk(e,ln):
    i=e.get('id') or ''; 
    d=e.get('d') or e.get('points')
    if d and not i.startswith('floor'):
        n=[float(x) for x in re.findall(r'-?\d+\.?\d*',d)]
        p=list(zip(n[::2],n[1::2]))
        if len(p)>1:L.append((i,LineString(p)))
    for c in e: walk(c,ln)
walk(t,'')
print(len(L), sorted(set(re.sub('<.*','',i) for i,_ in L))[:60])
U=unary_union([l for _,l in L]).buffer(4.5)
W,H=131.3,44.1
for name,(tx,ty) in dict(sw=(863,1200),mid=(1008,1055),east=(1215,1040)).items():
    r=[]
    for x in range(int(tx-330),int(tx+200),1):
        for y in range(int(ty-260),int(ty+220),1):
            b=box(x,y,x+W,y+H)
            if any(y-0<g<y+H for g in range(64,2048,128)): continue
            if U.intersects(b): continue
            from shapely.geometry import Point
            r.append((round(b.distance(Point(tx,ty))),x,y))
    r.sort(); print(name,len(r),r[:6]); s=[];[s.append(q) for q in r if all(abs(q[1]-z[1])+abs(q[2]-z[2])>25 for z in s)]; print("  spread",s[:12])
