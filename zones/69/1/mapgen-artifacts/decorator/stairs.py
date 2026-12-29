import math,re
F=[("north-chamber","stairs.north-upper",9,[(823,919),(808,923),(798,931),(793,946),(792.6,953)],[(823,935.5),(820,936),(811,942),(807,954)]),
("north-chamber","stairs.north-lower",8,[(809,969),(805,984),(800,995),(790,998),(776,999)],[(791.3,969),(791,972),(781,981),(776,981.5)]),
("west-hall","stairs.west-upper",8,[(757,983),(745,986),(733,996),(728,1015)],[(757,1000),(753,1000),(746,1014),(745,1016)]),
("west-hall","stairs.west-lower",8,[(728,1034),(730,1047),(737,1060),(761,1064)],[(745,1034),(745,1037),(751,1043),(761,1046.6)]),
("south-west","stairs.south-west",8,[(1000,1094),(1000,1097),(996,1119),(984,1125),(971,1129)],[(983,1094),(978,1109),(970,1112)]),
("south-east","stairs.south-east",8,[(1112.5,1221),(1113,1232),(1116,1248),(1129,1254),(1142,1257)],[(1128.5,1221),(1131,1235),(1142,1239.4)])]
def at(p,t):
    L=[math.dist(a,b) for a,b in zip(p,p[1:])]; s=t*sum(L)
    for a,b,l in zip(p,p[1:],L):
        if s<=l+1e-9: return (a[0]+(b[0]-a[0])*s/l,a[1]+(b[1]-a[1])*s/l)
        s-=l
    return p[-1]
f='out/decor.svg'; s=open(f).read()
s=re.sub(r'<path id="stairs\.[^\n]*\n','',s)
for area,i,n,o,q in F:
    out=''
    for k in range(n):
        a,b=at(o,k/(n-1)),at(q,k/(n-1)); l=math.dist(a,b); u=((b[0]-a[0])/l*2,(b[1]-a[1])/l*2)
        out+='<path id="%s-%d" class="rm-s-stair" data-layer="stairs" d="M%d,%d L%d,%d"/>\n'%(i,k+1,round(a[0]+u[0]),round(a[1]+u[1]),round(b[0]-u[0]),round(b[1]-u[1]))
    s=re.sub(r'(<g id="%s"[^>]*>\n)'%area,lambda m:m[1]+out,s)
open(f,'w').write(s)
