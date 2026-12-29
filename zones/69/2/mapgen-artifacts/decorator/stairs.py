import math
B={ # name: (inner side of the bend, outer side), both along the drawn walls, same direction
"north":([(984,835),(983,840),(975,853),(970,854.3)],[(1000,835),(1000,840),(996,864),(981,870),(972,871)]),
"middle":([(1048,899),(1048,902),(1042,915),(1035,918.5)],[(1064,899),(1064,910),(1059,927),(1046,934),(1036,935.4)]),
"west":([(771,935),(773,935),(787,942),(791.5,949.5)],[(771,920),(777,920),(799,925),(806,937),(807,944)]),
"south-west":([(792.5,1034),(788,1042),(777,1047),(773,1047.4)],[(807.7,1034),(806,1047),(799,1059),(781,1064),(773,1064)]),
"east":([(1174.7,835),(1171,848),(1161,856)],[(1191.6,835),(1192,842),(1189,862),(1174,870),(1165,871.3)]),
"east-lower":([(1139,873),(1138,873),(1130,887),(1128.8,893)],[(1136,857.4),(1128,859),(1118,866),(1113,884),(1112.4,893)]),
}
def at(p,t):
    d=[math.dist(a,b) for a,b in zip(p,p[1:])]; s=t*sum(d)
    for a,b,l in zip(p,p[1:],d):
        if s<=l+1e-9: return [a[i]+(b[i]-a[i])*s/l for i in(0,1)]
        s-=l
    return p[-1]
L=lambda p:sum(math.dist(a,b) for a,b in zip(p,p[1:]))
out=[]
for k,(i,o) in B.items():
    n=round((L(i)+L(o))/2/5); print(k,n+1,"lines, mid step",round((L(i)+L(o))/2/n,1))
    d=""
    for j in range(n+1):
        a,b=at(i,j/n),at(o,j/n); l=math.dist(a,b); u=[(b[q]-a[q])/l*2 for q in(0,1)]
        d+="M%d,%d L%d,%d "%(round(a[0]+u[0]),round(a[1]+u[1]),round(b[0]-u[0]),round(b[1]-u[1]))
    out.append(f'<path id="stairs-{k}" class="rm-s-stair" data-layer="stairs" d="{d.strip()}"/>')
s=open("decor.svg").read(); m='data-name="Cave">\n'; assert m in s
open("out/decor.svg","w").write(s.replace(m,m+"\n".join(out)+"\n"))
