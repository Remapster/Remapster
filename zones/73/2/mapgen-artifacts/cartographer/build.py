import re
def rot(p,k):
    for _ in range(k): p=(2048-p[1],p[0])
    return p
def pts(l,k=0,dx=0): return [tuple(a+b for a,b in zip(rot(p,k),(dx,0))) for p in l]
def d(l,z=False): return "M"+" L".join(f"{x},{y}" for x,y in l)+(" Z" if z else "")
B='rm-s-wall_built'
wall=lambda i,s:f'<path id="{i}" class="{B}" data-layer="walls" d="{s}"/>'
floor=lambda i,s:f'<path id="{i}" class="rm-f-floor_built" data-layer="floor-L0" d="{s}"/>'
g=[]
def north(dx):  # shoulders, sunken end and arcade, shared by both north halls
    f=lambda x,y:f"{x+dx},{y}"
    return " L".join(["",f(835,836),f(843,836),f(843,811),f(833,801)])+f" A87,87 0 0 1 {f(959,801)} L"+" L".join([f(949,811),f(949,836),f(957,836)])
def ledge(dx):
    f=lambda x,y:f"{x+dx},{y}"
    return f"M{f(843,836)} L{f(877,836)} L{f(877,825)} A19,19 0 0 1 {f(915,825)} L{f(915,836)} L{f(949,836)}"
halls={
 'nw':('Northwest hall','M957,908 L957,957 L835,957'+north(0)+' L957,884',0,('wall-t4abaa','ledge-t4abaa')),
 'ne':('Northeast hall','M1140,957 L1091,957'+north(256)+' L1213,957 L1164,957',256,('wall-t73642','ledge-t7ff53')),
 'se':('Southeast hall','M1091,1140 L1091,1091 L1213,1091 L1213,1213 L1091,1213 L1091,1164',None,('wall-t930f4',)),
 'sw':('Southwest hall','M908,1091 L957,1091 L957,1213 L835,1213 L835,1091 L884,1091',None,('wall-t8e40e',)),
}
for k,(n,s,dx,ids) in halls.items():
    e=[floor(f'floor-hall-{k}',s+' Z'),wall(ids[0],s)]
    if dx is not None: e.append(wall(ids[1],ledge(dx)))
    g.append((f'hall-{k}',n,e))
cid=[('nw','Northwest corridor','wall-td98eb','wall-t4087f'),('ne','Northeast corridor','wall-tb261e','wall-t574ee'),
     ('se','Southeast corridor','wall-t6d8ec','wall-t304c3'),('sw','Southwest corridor','wall-t9fd5e','wall-t12383')]
outer=[(957,884),(1036,884),(1036,993)]; inner=[(957,908),(1012,908),(1012,993)]
for k,(a,n,o,i) in enumerate(cid):
    e=[floor(f'floor-corridor-{a}',d(pts(outer+inner[::-1],k),1)),wall(o,d(pts(outer,k))),wall(i,d(pts(inner,k)))]
    j=[[(992,884),(992,892)],[(992,900),(992,908)],[(1012,928),(1020,928)],[(1028,928),(1036,928)]]
    e+=[wall(f'wall-corridor-{a}-door-{m+1}',d(pts(s,k))) for m,s in enumerate(j)]
    g.append((f'corridor-{a}',n,e))
e=[floor('floor-middle-room','M993,993 L1055,993 L1055,1055 L993,1055 Z')]
for k,i in enumerate(['wall-tbe64c','wall-t9263b','wall-t6a3b3','wall-tea7b8']):
    e.append(wall(i,d(pts([(1020,993),(993,993),(993,1020)],k))))
g.append(('middle-room','Middle room',e))
body="".join(f'<g id="{i}" data-name="{n}">\n'+"\n".join(e)+"\n</g>\n" for i,n,e in g)
s=open('drawing.svg').read()

n=[0,0]
def num(m):
    i=0 if m[1]=='floor' else 1; n[i]+=1; return f'id="{m[1]}-{n[i]}"'
body=re.sub(r'id="(floor|wall)-(?:hall|corridor|middle)[^"]*"',num,body)
open('out/drawing.svg','w').write(s.replace('</defs>\n</svg>','</defs>\n'+body+'</svg>'))
