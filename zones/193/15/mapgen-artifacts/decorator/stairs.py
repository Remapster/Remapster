import math,re
F={ # inner side, outer side, from one end of the flight to the other
'northwest-1':([(936,521),(936,525),(943,531),(954,535.3)],[(919,521),(922,534),(928,547),(949,552),(954,552)]),
'northwest-2':([(971,554),(976,556),(982,564),(984,573)],[(971,535.3),(983,538),(996,545),(1000,564),(999.5,573)]),
'northwest-3':([(984,587),(981,594),(966,601),(963,600.7)],[(998.5,587),(998,598),(992,612),(972,616),(963,616)]),
'northwest-4':([(950,616),(941,619),(937,633)],[(950,599),(937,602),(925,613),(922,622),(921.6,633)]),
'west-1':([(1111.4,706),(1111,710),(1109,718),(1104,724),(1101,725.5)],[(1127,706),(1124,735),(1111,742),(1101,744)]),
'west-2':([(1018,746),(1015,746),(1003,750),(1000.5,757)],[(1018,729),(1009,729),(999,732),(988,742),(983.5,757)]),
'west-3':([(984,774),(984,775),(978,789),(971,791.3)],[(1000,774),(1000,780),(995,800),(983,806),(971,808)]),
'east-1':([(1195.5,718),(1198,723),(1212,728),(1213,728.3)],[(1177.2,718),(1178,726),(1185,740),(1208,744),(1213,744)]),
'east-2':([(1238.5,845),(1237,850),(1220,855),(1219,855)],[(1256,845),(1254,855),(1247,868),(1221,871),(1219,871)]),
}
def at(p,t):
    L=[math.dist(a,b) for a,b in zip(p,p[1:])];d=t*sum(L)
    for a,b,l in zip(p,p[1:],L):
        if d<=l+1e-9: return (a[0]+(b[0]-a[0])*d/l,a[1]+(b[1]-a[1])*d/l)
        d-=l
    return p[-1]
s=[]
for k,(i,o) in F.items():
    ln=(sum(map(math.dist,i,i[1:]))+sum(map(math.dist,o,o[1:])))/2
    n=round(ln/5)+1
    d=''
    for j in range(n):
        a,b=at(i,j/(n-1)),at(o,j/(n-1));l=math.dist(a,b);u=((b[0]-a[0])/l,(b[1]-a[1])/l)
        d+='M%.1f,%.1f L%.1f,%.1f '%(a[0]+1.5*u[0],a[1]+1.5*u[1],b[0]-1.5*u[0],b[1]-1.5*u[1])
    print(k,n,round(ln))
    s.append(f'<path id="stairs-{k}" data-layer="stairs" class="rm-s-stair" d="{d.strip()}"/>')
t=open('decor.svg').read()
t=t.replace('data-name="North Tunnels">\n','data-name="North Tunnels">\n'+'\n'.join(s)+'\n')
ar=''.join(f'<use id="drop-{n}-hall" data-layer="decorations" href="#rm-one-way" x="{x-44}" y="{1382-21}" width="112" height="40" transform="rotate(-90 {x} 1382)"/>\n' for n,x in(('west',832),('east',1088)))
t=t.replace('data-name="Halls">\n','data-name="Halls">\n'+ar)
open('out/decor.svg','w').write(t)
