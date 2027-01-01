import re,math,sys
mode=sys.argv[1]   # Q or S (sampled)
s=open('scratch/base.svg').read()
W=[(1079,1104),(1070,1086),(1058,1085),(1051,1089),(1066,1105),(1050,1122),(1042,1140),(1041,1158),(1050,1174),(1057,1188),(1060,1203),(1053,1212),(1066,1218),(1072,1217),(1079,1200)]
E=[(1097,1104),(1106,1086),(1124,1086),(1135,1100),(1145,1115),(1157,1130),(1161,1143),(1138,1150),(1131,1168),(1123,1182),(1121,1196),(1125,1209),(1108,1218),(1104,1217),(1097,1200)]
KEEP={(1079,1104),(1079,1200),(1097,1104),(1097,1200)}
cuts={}
def cut(p,q):
    L=math.dist(p,q); d=min(10,.5*L)
    return (round(p[0]+(q[0]-p[0])*d/L,1),round(p[1]+(q[1]-p[1])*d/L,1))
for R in(W,E):
    for i,p in enumerate(R):
        if p not in KEEP: cuts[p]=(R[i-1],R[(i+1)%len(R)])
f=lambda p:f'{p[0]:g},{p[1]:g}'
def ring(R,pit):
    out=[]
    for i,p in enumerate(R):
        a,b=R[i-1],R[(i+1)%len(R)]
        if p in cuts and {a,b}==set(cuts[p]):
            u,v=cut(p,a),cut(p,b)
            if mode=='Q': out.append(f'L{f(u)} Q{f(p)} {f(v)}')
            else:
                m=(round((u[0]+2*p[0]+v[0])/4),round((u[1]+2*p[1]+v[1])/4))
                out+=[f'L{f(q)}' for q in (u,m,v)]
        else: out.append('L'+f(p))
    o=[]
    for x in out:
        if not o or o[-1]!=x:o.append(x)
    return 'M'+' '.join(o)[1:]+' Z'
def setd(i,fn):
    global s
    s,n=re.subn(rf'(<path id="{i}"[^>]*? d=")([^"]*)',lambda m:m[1]+fn(m[2]),s); assert n==1,i
setd('wall-41',lambda d:ring(W,1)); setd('wall-42',lambda d:ring(E,1))
for i in('wall-41','wall-42'): s=s.replace(f'id="{i}" class="rm-s-wall"',f'id="{i}" class="rm-s-wall_built"')
def floor(d):
    parts=[]
    for sub in re.findall(r'M[^Z]*Z',d):
        R=[tuple(map(float,x.split(','))) for x in re.findall(r'[\d.]+,[\d.]+',sub)]
        R=[(int(x),int(y)) for x,y in R]
        parts.append(ring(R,0) if any(p in cuts for p in R) else sub)
    return ' '.join(parts)
for i in('floor-7','floor-23','floor-30'): setd(i,floor)
open('out/drawing.svg','w').write(s)
