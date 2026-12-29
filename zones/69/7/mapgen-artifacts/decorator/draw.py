import math,re
def at(p,f):
    L=[math.dist(a,b) for a,b in zip(p,p[1:])];t=f*sum(L)
    for (a,b),l in zip(zip(p,p[1:]),L):
        if t<=l+1e-9: return (a[0]+(b[0]-a[0])*t/l,a[1]+(b[1]-a[1])*t/l)
        t-=l
    return p[-1]
def ln(p): return sum(math.dist(a,b) for a,b in zip(p,p[1:]))
F={ # outer side, inner side, from the high end down
'1':([(1099,729),(1118,734),(1125,745),(1127,760)],[(1096,744),(1107,747),(1110,758)]),
'2':([(1128,778),(1120,803),(1100,807),(1093,807)],[(1111,776),(1110,780),(1101,789),(1093,790)]),
'3':([(1079,791),(1066,794),(1056,800),(1049,818),(1049,823)],[(1079,807),(1073,807),(1066,823)]),
'4':([(1064,843),(1057,864),(1035,872),(1030,872)],[(1049,841),(1045,851),(1037,853),(1030,854)]),
'5':([(1049,950),(1049,940),(1060,925),(1074,921),(1079,921)],[(1063,952),(1067,942),(1079,937)]),
'6':([(1162,921),(1174,922),(1188,931),(1191,952)],[(1161,936),(1170,939),(1175,954)]),
'7':([(984,1163),(986,1176),(997,1188),(1020,1191)],[(1000,1162),(1003,1168),(1018,1176),(1020,1176)])}
out=[]
for k,(o,i) in F.items():
    n=round((ln(o)+ln(i))/2/5)
    for j in range(n+1):
        a,b=at(o,j/n),at(i,j/n);d=math.dist(a,b);g=2/d
        p=[round(v) for v in (a[0]+(b[0]-a[0])*g,a[1]+(b[1]-a[1])*g,b[0]+(a[0]-b[0])*g,b[1]+(a[1]-b[1])*g)]
        out.append(f'<path id="stair-{k}-{j+1}" class="rm-s-stair" data-layer="stairs" d="M{p[0]},{p[1]} L{p[2]},{p[3]}"/>')
for k,x,y,r in ((1,921,895,0),(2,927,1047,90),(3,1129,928,180),(4,1048,1184.5,0)):
    t=f' transform="rotate({r} {x} {y})"' if r else ''
    out.append(f'<use id="one-way-{k}" data-layer="decorations" href="#rm-one-way" x="{x-28.6:.1f}" y="{y-13.65:.2f}" width="72.8" height="26"{t}/>')
s=open('out/decor.svg').read()
s=re.sub(r'(<g id="caves" data-name="Caves">\n).*?(</g>)',lambda m:m[1]+'\n'.join(out)+'\n'+m[2],s,flags=re.S)
open('out/decor.svg','w').write(s)
