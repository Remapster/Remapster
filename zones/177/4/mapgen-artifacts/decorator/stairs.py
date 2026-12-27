import math
W=open('drawing.svg').read()
import re
def pts(i):
    d=re.search(r'id="%s"[^>]* d="([^"]*)"'%i,W).group(1)
    return [tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',d)]
O,I=pts('wall-t4b8c0'),pts('wall-t9bcbe')
def hit(p,a,w,far):
    dx,dy=math.cos(a),math.sin(a);r=[]
    for (x,y),(u,v) in zip(w,w[1:]):
        ex,ey=u-x,v-y;D=dx*ey-dy*ex
        if abs(D)<1e-9: continue
        t=((x-p[0])*ey-(y-p[1])*ex)/D;s=((x-p[0])*dy-(y-p[1])*dx)/D
        if t>0 and -1e-6<=s<=1+1e-6:r.append(t)
    return max(r) if far else min(r)
rays=[]
R=math.radians
rays+=[((x,1067),R(-90)) for x in (1222,1228,1234)]
rays+=[((1240,1067),R(-90+7.5*k)) for k in range(13)]
rays+=[((1240,1067+6*k),0) for k in range(1,8)]
rays+=[((1240,1109),R(7.5*k)) for k in range(1,13)]
rays+=[((x,1109),R(90)) for x in (1234,1228,1222)]
f=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
d=[]
for p,a in rays:
    i,o=hit(p,a,I,False)+1.5,hit(p,a,O,True)-1.5
    c,s=math.cos(a),math.sin(a)
    d.append('M%s,%s L%s,%s'%tuple(f(v) for v in (p[0]+c*i,p[1]+s*i,p[0]+c*o,p[1]+s*o)))
S=open('decor.svg').read()
g='<g id="ramp" data-name="Ramp">\n'
assert g in S
S=S.replace(g,g+''.join('  <path id="ramp-stair-%d" data-layer="stairs" class="rm-s-stair" d="%s"/>\n'%(n+1,x) for n,x in enumerate(d)))
open('out/decor.svg','w').write(S);print(len(d))
