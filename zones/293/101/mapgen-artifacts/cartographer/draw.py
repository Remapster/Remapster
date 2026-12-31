import math,re
C=1024; TR={}
for m in re.finditer(r'<path id="(wall-t\w+)"[^>]* d="([^"]+)"',open('walls.svg').read()):
    n=[float(v) for v in re.findall(r'[\d.]+',m[2])]; TR[m[1]]=list(zip(n[::2],n[1::2]))
def P(k,u,v):
    a=math.radians(11.25+22.5*k)  # clockwise from north
    return (round(C+u*math.sin(a)+v*math.cos(a)),round(C-u*math.cos(a)+v*math.sin(a)))
used=set()
def tid(pts,cond=lambda p:True,tol=14):
    # traced line whose middle lies nearest to that of pts
    cx=(min(p[0] for p in pts)+max(p[0] for p in pts))/2; cy=(min(p[1] for p in pts)+max(p[1] for p in pts))/2
    best=min(((math.hypot((min(p[0] for p in t)+max(p[0] for p in t))/2-cx,(min(p[1] for p in t)+max(p[1] for p in t))/2-cy),i) for i,t in TR.items() if i not in used))
    if best[0]<tol: used.add(best[1]); return best[1]
    return None
IN,OUT,SL=455.5,505.5,555.; A=471.
side=lambda u:22.3+(u-IN)*(24.6-22.3)/(OUT-IN)
# the rim's face meets the side of a base: r=A on the face's normal
def meet(k,s):
    lo,hi=440,500
    for _ in range(40):
        u=(lo+hi)/2; v=side(u)
        # distance along the normal of the face on side s, 11.25 degrees off
        r=u*math.cos(math.radians(11.25))+v*math.sin(math.radians(11.25))
        lo,hi=(u,hi) if r<A else (lo,u)
    return P(k,u,s*side(u))
d=lambda p,z='':'M'+' L'.join(f'{x},{y}' for x,y in p)+z
walls=[];new=0
def wall(p,z='',x='',i=None):
    global new
    i=i or tid(p)
    if not i: new+=1; i=f'wall-{new}'
    walls.append((i,f'<path id="{i}" class="rm-s-wall_built" data-layer="walls"{x} d="{d(p,z)}"/>'))
WAY={15,0,7,8}
slabs=[];floor=[]
N=[(942,474),(942,432),(984,420),(1050,418),(1106,432),(1106,474)]
S=[(2048-x,2048-y) for x,y in N]
ways={'north-way':[],'south-way':[]}
for k in range(16):
    L,R=meet(k,-1),meet(k,1)
    il,ir,ol,o_r=P(k,IN,-22.3),P(k,IN,22.3),P(k,OUT,-24.6),P(k,OUT,24.6)
    wall([L,il,ir,R,o_r,ol],' Z')
    sl,sr=P(k,SL,-26.7),P(k,SL,26.7)
    if k not in WAY:
        s=[ol,sl,sr,o_r]; slabs.append(s); wall(s,'',' data-unreached="1"')
    if k not in (15,7): wall([R,meet((k+1)%16,-1)])
    # floor, clockwise
    if k==0: floor+=[o_r_way for o_r_way in ()]
    inner=[L,il,ir,R]
    if k==15: floor+=[L,il,ir,P(15,OUT,24.6),P(15,OUT,-24.6),sl]+N+[P(0,SL,26.7),P(0,OUT,24.6),P(0,OUT,-24.6)]
    elif k==0: floor0=[il,ir,R]
    elif k==7: floor+=[L,il,ir,P(7,OUT,24.6),P(7,OUT,-24.6),sl]+S+[P(8,SL,26.7),P(8,OUT,24.6),P(8,OUT,-24.6)]
    elif k==8: floor+=[il,ir,R]
    else: floor+=inner
floor=floor0+floor
def way(name,k1,k2,pts,ids):
    a,b=P(k1,OUT,-24.6),P(k2,OUT,24.6); s1,s2=P(k1,SL,-26.7),P(k2,SL,26.7)
    for i,p in zip(ids,([a,s1,pts[0],pts[1]],pts[1:5],[pts[4],pts[5],s2,b])):
        ways[name].append(f'<path id="{i}" class="rm-s-wall_built" data-layer="walls" d="{d(p)}"/>')
way('north-way',15,0,N,('wall-ta0098','wall-tec977','wall-tc30bf'))
way('south-way',7,8,S,('wall-tef614','wall-t35fed','wall-tacfe5'))
o=['<g id="arena" data-name="Arena">',f'<path id="floor-1" class="rm-f-floor_built" data-layer="floor-L0" d="{d(floor," Z")}"/>']
o+=[f'<path id="floor-{i+2}" class="rm-f-floor_built" data-layer="floor-L0" d="{d(s," Z")}"/>' for i,s in enumerate(slabs)]
o+=[w for _,w in walls]+['</g>']
for n,t in (('north-way','North Way'),('south-way','South Way')): o+=[f'<g id="{n}" data-name="{t}">',*ways[n],'</g>']
f=open('out/drawing.svg').read(); head=f[:f.index('</defs>')+7]
open('out/drawing.svg','w').write(head+'\n'+'\n'.join(o)+'\n</svg>\n')
print(len(walls),new,[i for i,_ in walls])
