# R-03: shut gates. a, b = the facing ends of the two blocks (drawing.svg), each from side 1 to side 2
import math
G={ 'gate-g6-2a0':((834,700),(842,700),(834,708),(842,708)),
 'gate-k6-2a1':((1404,703),(1404,712),(1412,703),(1412,712)),
 'gate-l5-2a2':((1494,572),(1503,572),(1494,580),(1503,580)),
 'gate-h7-2a3':((1072,889),(1079,886),(1076,900),(1083,896)),
 'gate-k9-2a4':((1435,1168),(1435,1176),(1445,1168),(1445,1176)),
 'gate-g11-2a5':((892,1424),(892,1433),(901,1424),(901,1433)),
 'gate-j12-2a6':((1227,1467),(1235,1467),(1227,1476),(1235,1476))}
mid=lambda p,q:((p[0]+q[0])/2,(p[1]+q[1])/2)
out=[]
for n,(a1,a2,b1,b2) in G.items():
    A,B=mid(a1,a2),mid(b1,b2); L=math.dist(A,B)
    u=((B[0]-A[0])/L,(B[1]-A[1])/L); v=(-u[1],u[0])
    def hit(off,p,q,inset):   # where the line along u at offset off meets the face p-q, moved inset along u
        o=(A[0]+v[0]*off,A[1]+v[1]*off); f=(q[0]-p[0],q[1]-p[1])
        t=((p[0]-o[0])*f[1]-(p[1]-o[1])*f[0])/(u[0]*f[1]-u[1]*f[0])+inset
        return '%g,%g'%(round(o[0]+u[0]*t,2),round(o[1]+u[1]*t,2))
    def strip(o1,o2,ins):
        return 'M%s L%s L%s L%s Z'%(hit(o1,a1,a2,ins),hit(o1,b1,b2,-ins),hit(o2,b1,b2,-ins),hit(o2,a1,a2,ins))
    print(n,'opening',round(L,1))
    P=lambda s,c,d:out.append('<path id="%s%s" data-layer="decorations" class="%s" d="%s"/>'%(n,s,c,d))
    if '2a3' in n: P('-locked','rm-f-gate_locked',strip(-1.25,1.25,1.5))
    P('-a','rm-f-ink',strip(-2.75,-1.25,1)); P('-b','rm-f-ink',strip(1.25,2.75,1))
p='out/decor.svg'; s=open(p).read(); assert 'id="gate-' not in s
m='</g>\n<g id="exits"'; assert s.count(m)==1
s=s.replace(m,'\n'.join(out)+'\n'+m); open(p,'w').write(s); print('\n'.join(out))
