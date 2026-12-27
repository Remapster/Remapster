import re,math
T={}
for m in re.finditer(r'<path id="(wall-[^"]+)"[^>]*? d="([^"]+)"',open('walls.svg').read()):
    T[m[1]]=[tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',m[2])]
def rdp(p,e):
    if len(p)<3:return p
    a,b=p[0],p[-1];L=math.dist(a,b) or 1
    d=[abs((b[0]-a[0])*(q[1]-a[1])-(b[1]-a[1])*(q[0]-a[0]))/L for q in p[1:-1]]
    i=max(range(len(d)),key=d.__getitem__)
    return [a,b] if d[i]<=e else rdp(p[:i+2],e)[:-1]+rdp(p[i+1:],e)
nw=[(1000,640)]+T['wall-tea1b8'][::-1][1:]+[(1064,708),(1067,720)]
e=[(1067,720)]+T['wall-t9920b'][::-1][2:]
s=[(872,1280)]+T['wall-t87938'][1:]+[(1346,919),(1334,920)]
e2=[(1334,920)]+T['wall-t4daf7'][1:]+[(1287,984),(1280,984)]
w0=[(984,640),(983,650)]+T['wall-t82ab7']+[(1026,681),(1036,683)]
w=T['wall-t549ec'][::-1]
W={k:rdp(v,1.0 if k=='wall-tea1b8' else 1.8) for k,v in {'wall-tea1b8':nw,'wall-t9920b':e,'wall-t87938':s,'wall-t4daf7':e2,'wall-t82ab7':w0,'wall-t549ec':w}.items()}
# ring: west side north->south, south end, east side of the south, east way inner side, east end, outer side, north end
ring=W['wall-t82ab7']+W['wall-t549ec'] + W['wall-t87938']+W['wall-t4daf7'] + W['wall-t9920b'][::-1]+W['wall-tea1b8'][::-1]
R=[]
for q in ring:
    if not R or R[-1]!=q:R.append(q)
P1=[(1093,1290),(1098,1290),(1100,1294),(1098,1297),(1093,1297),(1092,1294)]
P2=[(1072,1349),(1075,1347),(1079,1350),(1078,1354),(1075,1356),(1072,1354)]
P3=[(1043,1323),(1047,1325),(1050,1328),(1048,1331),(1043,1331),(1040,1327)]
d=lambda p,z='':'M'+' L'.join(f'{x},{y}' for x,y in p)+z
o=['<g id="caves" data-name="Ordelle\'s Caves">']
o.append(f'<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" d="{d(R," Z")} {d(P1," Z")} {d(P2," Z")} {d(P3," Z")}"/>')
for i,c in {'floor-2':[(984,640),(1000,640),(1003,622),(1011,604),(976,604),(982,622)],
 'floor-3':[(1280,984),(1280,999),(1262,1000),(1244,1000),(1244,985),(1262,985)],
 'floor-4':[(856,1280),(872,1280),(872,1298),(873,1316),(856,1316),(856,1298)]}.items():
    o.append(f'<path id="{i}" class="rm-f-floor_field" data-layer="context" d="{d(c," Z")}"/>')
for k,v in W.items(): o.append(f'<path id="{k}" class="rm-s-wall" data-layer="walls" d="{d(v)}"/>')
for i,p in (('wall-1',P1),('wall-2',P2),('wall-3',P3)): o.append(f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{d(p," Z")}"/>')
o.append('</g>')
f=re.sub(r'<g id="caves".*?</g>\s*','',open('drawing.svg').read(),flags=re.S)
open('out/drawing.svg','w').write(f.replace('</svg>','\n'.join(o)+'\n</svg>'))
print({k:len(v) for k,v in W.items()},len(R))
