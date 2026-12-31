import re, random, math, json
from shapely.geometry import Polygon
fb=json.load(open('decorator.feedback.json'))['remarks'][0]['text']
P=[tuple(map(int,m)) for m in re.findall(r'\((\d+),(\d+)\)',fb.split('as on the game map:')[1].split('It covers')[0])]
random.seed(14715)
out=[]
for i,p in enumerate(P):
    q=P[(i+1)%len(P)]; out.append(p)
    L=math.dist(p,q); n=int(L//9)
    s=random.choice((-1,1))
    for k in range(1,n+1):
        t=(k+random.uniform(-.2,.2))/(n+1); a=s*random.uniform(.7,2.0); s=-s
        out.append((round(p[0]+(q[0]-p[0])*t-(q[1]-p[1])/L*a),round(p[1]+(q[1]-p[1])*t+(q[0]-p[0])/L*a)))
hole=Polygon(out); assert hole.is_valid,'hole'
rim=Polygon(hole.buffer(3,join_style='mitre',mitre_limit=1.6).exterior).simplify(.6)
rp=[(round(x),round(y)) for x,y in rim.exterior.coords[:-1]]
R=Polygon(rp); assert R.is_valid and R.contains(hole),'rim'
print(len(P),len(out),len(rp),hole.bounds,R.bounds,'min rim',R.exterior.distance(hole))
d=lambda a:'M'+' L'.join(f'{x},{y}' for x,y in a)+'Z'
f='out/decor.svg'; s=open(f).read()
s=re.sub(r'<path id="burnt-hole[^>]*/>\n','',s)
new=(f'<path id="burnt-hole-rim" data-layer="landmarks" class="rm-f-ink_deco" d="{d(rp)}"/>\n'
     f'<path id="burnt-hole" data-layer="landmarks" class="rm-f-ink" d="{d(out)}"/>\n')
s=s.replace('data-name="East tunnels">\n','data-name="East tunnels">\n'+new)
s=s.replace('x="1491.6" y="1003.7" width="33.6" height="12" transform="rotate(90 1504.8 1010)"','x="1491.6" y="1008.7" width="33.6" height="12" transform="rotate(90 1504.8 1015)"')
open(f,'w').write(s)
