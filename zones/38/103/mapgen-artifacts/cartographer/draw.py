import re
w=open('walls.svg').read()
def dp(p,e):
    if len(p)<3:return p
    (a,b),(c,d)=p[0],p[-1];L=((c-a)**2+(d-b)**2)**.5
    ds=[abs((c-a)*(b-y)-(a-x)*(d-b))/L if L else ((x-a)**2+(y-b)**2)**.5 for x,y in p]
    i=max(range(len(p)),key=ds.__getitem__)
    return [p[0],p[-1]] if ds[i]<=e else dp(p[:i+1],e)[:-1]+dp(p[i:],e)
def tr(i):
    d=re.search(r'id="%s".*? d="([^"]+)"'%i,w).group(1)
    p=[tuple(map(int,q)) for q in re.findall(r'(\d+),(\d+)',d)]
    q=dp(p+[p[0]],1.2)[:-1]; print(i,len(p),len(q))
    return 'M'+' L'.join('%d,%d'%t for t in q)+' Z'
A=[('north-west-ground','North-west ground','wall-t6e8b3','wall-t2d732',[]),
('north-east-ground','North-east ground','wall-t0142c',None,['M1281,603 L1281,644','M1262,617 L1281,617','M1289,668 L1289,635 L1294,635 L1294,629 L1334,629','M1289,655 L1314,655']),
('west-ground','West ground','wall-tbdb0e',None,[]),
('south-east-ground','South-east ground','wall-tb2bd4','wall-t84fb1',['M1309,1001 L1309,992 L1329,992']),
('south-ground','South ground','wall-t20444',None,['M1082,1416 L1082,1444 L1056,1444','M1101,1416 L1101,1444 L1132,1444','M1048,1460 L1082,1460 L1082,1525','M1124,1531 L1124,1555 L1115,1555'])]
o=[];N=[0]
def nx():
    N[0]+=1;return N[0]
for g,n,out,hole,walls in A:
    a=tr(out);h=tr(hole) if hole else None
    o.append(f'<g id="{g}" data-name="{n}">\n<path id="floor-{nx()}" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" d="{a}{" "+h if h else ""}"/>')
    o.append(f'<path id="{out}" class="rm-s-wall" data-layer="walls" d="{a}"/>')
    if h:o.append(f'<path id="{hole}" class="rm-s-wall" data-layer="walls" d="{h}"/>')
    for k,d in enumerate(walls,1):o.append(f'<path id="wall-{nx()}" class="rm-s-wall_built" data-layer="walls" d="{d}"/>')
    o.append('</g>')
s=open('drawing.svg').read()
open('out/drawing.svg','w').write(s.replace('</svg>','\n'.join(o)+'\n</svg>'))
