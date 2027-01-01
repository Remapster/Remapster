import re,math
# id: wall end A, wall end B (centre-line ends), shift of the pair (dx,dy)
# clear way = |AB| - 3 (half a wall line at each end); under 12 px, so 2.5 px between the lines
s2=1.9/math.sqrt(2)
G={'2c0':((1406,1169),(1400,1175),(0,0)),
'2c1':((1342,1113),(1348,1119),(s2,-s2)),   # thick wall: the gate stands at its outer face
'2c2':((1353,1051),(1347,1057),(s2,s2)),
'2c3':((1088,1091),(1088,1101),(0,0)),'2c4':((1213,875),(1213,885),(0,0)),'2c5':((1086,775),(1086,785),(0,0)),
'2c6':((679,762),(689,762),(0,0)),'2c7':((798,618),(798,628),(0,0)),'2c8':((718,602),(724,596),(0,0)),
'2c9':((764,1086),(772,1086),(0,0)),'2ca':((1436,1073),(1432,1081),(0,0))}
CUT=1.0; GAP=2.5; T=1.5
f=lambda v:f'{v:.2f}'.rstrip('0').rstrip('.')
out=''
for k,(a,b,sh) in G.items():
    L=math.dist(a,b);ux,uy=(b[0]-a[0])/L,(b[1]-a[1])/L;nx,ny=-uy,ux
    d=''
    for lo in (GAP/2,-GAP/2-T):
        q=[(CUT,lo),(L-CUT,lo),(L-CUT,lo+T),(CUT,lo+T)]
        p=[(a[0]+sh[0]+ux*t+nx*n,a[1]+sh[1]+uy*t+ny*n) for t,n in q]
        d+='M'+' L'.join(f'{f(x)},{f(y)}' for x,y in p)+' Z '
    print(k,'clear',round(L-3,1))
    out+=f'<path id="gate.{k}" data-layer="decorations" class="rm-f-ink" d="{d.strip()}"/>\n'
s=open('out/decor.svg').read()
s=re.sub(r'<path id="gate\.2c[^>]*/>\n','',s)
m=re.search(r'<use id="drop\.plateau-south"[^>]*/>\n',s)
open('out/decor.svg','w').write(s[:m.end()]+out+s[m.end():])
