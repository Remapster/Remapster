import re
# every area: name, outline, openings (door segments at the middle of each neck)
halls={'hall-g4':(832,472),'hall-f5':(672,632),'hall-g5':(832,632),'hall-h5':(992,632),'hall-i6':(1152,792),
'hall-h8':(992,952),'hall-j8':(1312,952),'hall-i9':(1152,1112),'hall-f10':(672,1272),'hall-g10':(832,1272),'hall-h10':(992,1272),'hall-g12':(832,1432)}
doors={'hall-g4':'WE','hall-f5':'NES','hall-g5':'WE','hall-h5':'WNE','hall-i6':'NWE','hall-h8':'WNS','hall-j8':'NS','hall-i9':'WES','hall-f10':'NES','hall-g10':'WE','hall-h10':'WES','hall-g12':'WE'}
def cor(x,y,open_):  # 104 px square, corner towards the two arms' outside
    return x,y,open_
# x0,y0 of the 104 box; outer corner; the arms
cors={'corridor-f4':(714,514,'NW'),'corridor-h4':(990,514,'NE'),'corridor-i5':(1150,674,'NE'),'corridor-h7':(1034,834,'NW'),'corridor-j7':(1310,834,'NE'),
'corridor-h9':(1034,1110,'SW'),'corridor-j9':(1310,1110,'SE'),'corridor-i10':(1150,1270,'SE'),'corridor-f12':(714,1430,'SW'),'corridor-h12':(990,1430,'SE')}
A={}
def ring(n,pts,segs):  # insert a half neck at each opening; returns ring pts and list of door edges
    out=[];cut=set();m=len(pts)
    for i in range(m):
        a,b=pts[i],pts[(i+1)%m];out.append(a)
        for (p,q,p2,q2) in segs:
            if (a[0]==b[0]==p[0]==q[0] and min(a[1],b[1])<=p[1]<=max(a[1],b[1])) or (a[1]==b[1]==p[1]==q[1] and min(a[0],b[0])<=p[0]<=max(a[0],b[0])):
                d=lambda u:abs(u[0]-a[0])+abs(u[1]-a[1])
                L=[(p,p2),(q,q2)] if d(p)<d(q) else [(q,q2),(p,p2)]
                out+=[L[0][0],L[0][1],L[1][1],L[1][0]];cut.add((L[0][1],L[1][1]))
    A[n]=(out,cut)
for n,(x,y) in halls.items():
    s=144;c=72;S=[]
    for d in doors[n]:
        S.append({'N':((x+c-8,y),(x+c+8,y),(x+c-8,y-8),(x+c+8,y-8)),'S':((x+c-8,y+s),(x+c+8,y+s),(x+c-8,y+s+8),(x+c+8,y+s+8)),
        'W':((x,y+c-8),(x,y+c+8),(x-8,y+c-8),(x-8,y+c+8)),'E':((x+s,y+c-8),(x+s,y+c+8),(x+s+8,y+c-8),(x+s+8,y+c+8))}[d])
    ring(n,[(x,y),(x+s,y),(x+s,y+s),(x,y+s)],S)
for n,(x,y,o) in cors.items():
    # NW form in local px: box 104, arms 58 wide, door middle 30 from the outer side
    P=[(0,0),(104,0),(104,58),(58,58),(58,104),(0,104)]
    S=[((104,22),(104,38),(110,22),(110,38)),((22,104),(38,104),(22,110),(38,110))]
    f=lambda p:(x+(104-p[0] if 'E' in o else p[0]),y+(104-p[1] if 'S' in o else p[1]))
    ring(n,[f(p) for p in P],[tuple(f(p) for p in s) for s in S])
ring('great-hall',[(590,870),(714,870),(714,794),(774,794),(774,870),(898,870),(898,994),(974,994),(974,1054),(898,1054),(898,1178),(774,1178),(774,1254),(714,1254),(714,1178),(590,1178)],
 [((736,794),(752,794),(736,784),(752,784)),((974,1016),(974,1032),(984,1016),(984,1032)),((736,1254),(752,1254),(736,1264),(752,1264))])
# traced ids: the longest traced line that runs along the piece
T={}
for m in re.finditer(r'<path id="(wall-t\w+)"[^>]* d="([^"]*)"',open('walls.svg').read()):
    T[m[1]]=[tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',m[2])]
used=set()
part={ # partitions, one line each, on the middle of the pillars
'hall-f5':[('wall-t753ab',[(708,668),(780,668),(780,740),(708,740)]),('wall-tb4f07',[(672,704),(744,704)])],
'hall-f10':[('wall-t94d61',[(708,1308),(780,1308),(780,1416)]),('wall-t2b8ad',[(708,1380),(780,1380)]),('wall-t74bd3',[(672,1344),(744,1344)])],
'hall-h5':[('wall-t772bf',[(1028,632),(1028,740)]),('wall-td0563',[(1028,668),(1100,668),(1100,740)]),('wall-t4d5c5',[(1064,704),(1064,776)])],
'hall-h10':[('wall-t57bbc',[(1028,1308),(1028,1416)]),('wall-t808e9',[(1028,1380),(1100,1380),(1100,1308)]),('wall-tc1aa5',[(1064,1272),(1064,1344)])],
'hall-i6':[('wall-t842b9',[(1188,900),(1188,828),(1260,828),(1260,900)]),('wall-t75926',[(1224,864),(1224,936)])],
'hall-i9':[('wall-t86828',[(1188,1148),(1188,1220),(1260,1220),(1260,1148)]),('wall-t699ea',[(1224,1112),(1224,1184)])],
'hall-g5':[('wall-t1fe60',[(824,696),(824,712)])]}
for v in part.values(): used|={i for i,_ in v}
def near(p,L):
    return any(min((p[0]-a[0]-(t:=max(0,min(1,(((p[0]-a[0])*(b[0]-a[0])+(p[1]-a[1])*(b[1]-a[1]))/(((b[0]-a[0])**2+(b[1]-a[1])**2) or 1)))))*(b[0]-a[0]))**2+(p[1]-a[1]-t*(b[1]-a[1]))**2 for _ in [0])<12 for a,b in zip(L,L[1:]))
k=0;G=[]
P=lambda pts,z='':'M'+' L'.join(f'{x},{y}' for x,y in pts)+z
for n,(o,cut) in A.items():
    nm=n.split('-');name='Great hall' if n=='great-hall' else f'{nm[0].title()} {nm[1].upper()[0]}-{nm[1][1:]}'
    m=len(o);st=next(i for i in range(m) if (o[i],o[(i+1)%m]) in cut)
    r=o[st+1:]+o[:st+1];ch=[[r[0]]]
    for a,b in zip(r,r[1:]):
        if (a,b) in cut: ch.append([b])
        else: ch[-1].append(b)
    L=[]
    hole=''
    if n=='great-hall':
        oc=[(737,1021),(741,1017),(747,1017),(751,1021),(751,1027),(747,1031),(741,1031),(737,1027)]
        hole=' '+P(oc,' Z')
    L.append(f'<path id="floor-{len(G)+1}" data-layer="floor-L0" class="rm-f-floor_built" fill-rule="evenodd" d="{P(o," Z")}{hole}"/>')
    for c in ch:
        c=[p for i,p in enumerate(c) if i in(0,len(c)-1) or not(c[i-1][0]==p[0]==c[i+1][0] or c[i-1][1]==p[1]==c[i+1][1])]
        pts=[(a[0]+(b[0]-a[0])*t/20,a[1]+(b[1]-a[1])*t/20) for a,b in zip(c,c[1:]) for t in range(21)]
        s=sorted(((sum(near(p,l) for p in pts),i) for i,l in T.items() if i not in used),reverse=True)
        if s[0][0]>8: i=s[0][1];used.add(i)
        else: k+=1;i=f'wall-{k}'
        L.append(f'<path id="{i}" data-layer="walls" class="rm-s-wall_built" d="{P(c)}"/>')
    for i,p in part.get(n,[]): L.append(f'<path id="{i}" data-layer="walls" class="rm-s-wall_built" d="{P(p)}"/>')
    if hole: L.append(f'<path id="wall-t261ec" data-layer="walls" class="rm-s-wall_built" d="{hole.strip()}"/>')
    G.append(f'<g id="{n}" data-name="{name}">\n'+'\n'.join(L)+'\n</g>')
s=open('drawing.svg').read()
open('out/drawing.svg','w').write(s.replace('</svg>','\n'.join(G)+'\n</svg>'))
print(len(G),k)
