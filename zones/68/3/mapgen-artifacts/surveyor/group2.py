import json,sys
g=json.load(open('walkable.geojson'));P=[]
for f in g['features']:
    p=f['properties']
    if p.get('kind')!='walkable' or p['level']==0: continue
    def pts(c):
        if isinstance(c[0],(int,float)): yield c
        else:
            for x in c: yield from pts(x)
    q=list(pts(f['geometry']['coordinates']));xs=[a[0] for a in q];ys=[a[1] for a in q]
    if p['level']==1 and p['piece']==4: continue   # shrine stair, real floor
    P.append(([min(xs),min(ys),max(xs),max(ys)],p['h']))
S=float(sys.argv[1])
STEEP=[(249,241,256,253),(288,241,296,253),(256,211,272,224),(341,262,352,277)]
def steep(b): return any(b[0]<z[2] and b[2]>z[0] and b[1]<z[3] and b[3]>z[1] for z in STEEP)
C=[(list(b),list(h),h[0],1) for b,h in P]
def U(a,b):
    return ([min(a[0][0],b[0][0]),min(a[0][1],b[0][1]),max(a[0][2],b[0][2]),max(a[0][3],b[0][3])],[min(a[1][0],b[1][0]),max(a[1][1],b[1][1])],max(a[2],b[2]),a[3]+b[3])
def ar(b): return (b[2]-b[0])*(b[3]-b[1])
while True:
    best=None
    for i in range(len(C)):
        for j in range(i):
            u=U(C[i],C[j]); b,h,t,n=u
            if steep(b): continue
            # every piece the box meets must have its low height within S of the box's lowest (its floor lies 4 yalm or more lower)
            if any(q[0]<b[2] and q[2]>b[0] and q[1]<b[3] and q[3]>b[1] and k[0]-h[0]>S and k[0]<h[1] and False for q,k in P): continue
            if t-h[0]>S: continue
            # and no piece it meets may lie lower than the box's low height
            if any(q[0]<b[2] and q[2]>b[0] and q[1]<b[3] and q[3]>b[1] and k[0]>h[1]-0 and k[0]-h[1]>4 for q,k in P): continue
            c=ar(b)
            if best is None or c<best[0]: best=(c,i,j,u)
    if not best or best[0]>float(sys.argv[2]): break
    _,i,j,u=best; C=[c for k,c in enumerate(C) if k not in(i,j)]+[u]
ops=[{"op":"notfloor","box":[round(b[0]-.3,1),round(b[1]-.3,1),round(b[2]+.3,1),round(b[3]+.3,1)],"h":[round(h[0]-.2,1),round(h[1]+.3,1)],"why":"cave ceiling, roots, branches and column tops 4 yalms or more over the floor: nobody gets up there"} for b,h,t,n in sorted(C,key=lambda c:(c[0][1],c[0][0]))]
print(len(P),len(ops))
t=json.load(open('out/trim.json'));T=t['trims'][0]
solid="ground buried under the solid shrine: nobody can get there"
T['ops']=[o for o in T['ops'] if o['op']!='notfloor']+[
 {"op":"notfloor","box":[220.2,318.3,228.5,321.7],"h":[-15.3,-14.3],"why":solid+" (under the stairway)"},
 {"op":"notfloor","box":[215.2,316.4,220.2,323.6],"h":[-15.3,-14.3],"why":solid+" (under the tower)"},
 {"op":"notfloor","box":[216.8,315.2,218.6,325.2],"h":[-15.3,-14.3],"why":solid+" (under the tower's wings)"}]+ops+[{"op":"notfloor","box":[215,314,222.5,326],"h":[-5.5,20],"why":"ledges and top of the shrine's tower, over its platform: nobody gets up there"}]
T['ops'][0]['above']=float(sys.argv[3])
json.dump(t,open('scratch/try.json','w'),indent=1)
