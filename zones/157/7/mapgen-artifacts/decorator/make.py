import subprocess, math, json, numpy as np
from scipy.optimize import least_squares
C=(1018,1019)
obs=[(490,977),(494,931),(526,843),(1542,933),(1530,888),(1511,847),(1546,1070),(1538,1115),(1526,1159),(510,1162),(498,1117),(490,1071)]
obs=[(-abs(x-C[0]),-abs(y-C[1])) for x,y in obs]
obs+=[(-abs(y-C[1]),-abs(x-C[0])) for x,y in [(1200,1507),(1159,1527),(1115,1539),(1070,1547),(932,1543),(888,1531),(843,527),(886,507),(931,495),(977,487),(1117,499),(1161,511),(1203,533)]]
t=np.linspace(0,1,200)[:,None]
def cur(p):
    P=[np.array(q,float) for q in [(-532,0),(-532,-p[0]),(p[1],p[2]),(-438,-239)]]
    return (1-t)**3*P[0]+3*(1-t)**2*t*P[1]+3*(1-t)*t*t*P[2]+t**3*P[3]
f=lambda p:[np.hypot(*(cur(p)-o).T).min() for o in obs]
s=least_squares(f,[90,-500,-180],loss='soft_l1'); a,bx,by=[round(v) for v in s.x]
print(a,bx,by,np.round(f([a,bx,by]),1))
# west, going north then round clockwise: quarter = W mid -> N mid
seg=[[(-532,-a),(bx,by),(-438,-239)],[(-443,-286),(-418,-313),(-379,-314)],[(-368,-328),(-354,-336),(-338,-338)]]
pts=[(-532,0)]+[p for g in seg for p in g]
back=[(y,x) for x,y in pts[::-1]][1:]          # mirrored on the diagonal
quarter=pts+back                                # W mid .. N mid
full=quarter[:]
q=quarter
for _ in range(3):
    q=[(-y,x) for x,y in q]; full+=q[1:]
P=[(x+C[0],y+C[1]) for x,y in full]
d=f'M{P[0][0]},{P[0][1]}'
for i in range(1,len(P),3): d+=' C'+' '.join(f'{x},{y}' for x,y in P[i:i+3])
d+=' Z'
def add(area,xml): subprocess.run(['./mgpy','svgq.py','add',area,xml],check=True,stdout=subprocess.DEVNULL)
add('hall',f'<path id="tower-outline" data-layer="landmarks" class="rm-s-decoration" data-unreached="1" d="{d}"/>')
g=''
for i in range(31):
    w=math.radians(90-9*i); c,s_=math.cos(w),math.sin(w)
    add('spiral-stairs',f'<line id="stair-{i+1}" data-layer="stairs" class="rm-s-stair" x1="{832+19*c:.1f}" y1="{832+19*s_:.1f}" x2="{832+57*c:.1f}" y2="{832+57*s_:.1f}"/>')
lab={"id":"floor.seventh","type":"place","anchor":{"map":[1024,419]},"label":{"text":"Seventh Floor","offset":[0,0],"align":"center","valign":"middle"},"note":"gamemap: printed at (1024, 419)"}
json.dump({"units":"px","labels":[lab]},open('out/labels.json','w'),indent=1)
