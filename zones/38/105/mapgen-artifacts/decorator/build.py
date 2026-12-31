import re,json,math,collections
floors={}
d=open('drawing.svg').read()
for g,p in re.findall(r'<g id="(field-\w+)".*?<path id="floor-\d" class="[^"]*" data-layer="floor-L0" d="([^"]*)"',d,re.S):
    floors[g]=[tuple(map(int,q.split(','))) for q in re.findall(r'\d+,\d+',p)]
def ins(p,P):
    r=False
    for (a,b),(c,e) in zip(P,P[1:]+P[:1]):
        if (b>p[1])!=(e>p[1]) and p[0]<(c-a)*(p[1]-b)/(e-b)+a: r=not r
    return r
def dseg(p,a,b):
    vx,vy=b[0]-a[0],b[1]-a[1];t=max(0,min(1,((p[0]-a[0])*vx+(p[1]-a[1])*vy)/(vx*vx+vy*vy or 1)))
    return math.hypot(p[0]-a[0]-t*vx,p[1]-a[1]-t*vy)
def clear(p,P): return ins(p,P) and min(dseg(p,a,b) for a,b in zip(P,P[1:]+P[:1]))>3
def treefits(x,y,P): # crown and trunk of the stencil
    return all(clear((x+i,y+j),P) for i,j in [(-20,-30),(20,-30),(-10,-47),(10,-47),(-20,-20),(20,-20),(0,0),(-7,-12),(7,-12)])
arches=[('field-north',812,640),('field-east',1388,736),('field-west',428,1024),('field-south',1104,1216)]
rocks=[('field-south',1015,1291),('field-south',1209,1314),('field-west',442,1133),('field-north',939,680)]
bonebox=[(546,1230,622,1374),(1166,1324,1214,1420),(1380,786,1486,822)]
line=[l for l in open('brief.md') if l.startswith('| ground.ops[3]')][0]
pts=[]
for a,b,c,e in re.findall(r'\((\d+), (\d+)\) to \((\d+), (\d+)\)',line):
    a,b,c,e=map(int,(a,b,c,e));x,y=(a+c)/2,(b+e)/2
    if c-a<4 or e-b<4 or c-a>10: continue
    if any(math.hypot(x-X,y-Y)<27 for _,X,Y in arches):continue
    if any(math.hypot(x-X,y-Y)<9 for _,X,Y in rocks+[('',534,1242),('',520,1237)]):continue
    if any(A-2<=x<=C+2 and B-2<=y<=D+2 for A,B,C,D in bonebox):continue
    pts.append((x,y))
print(len(pts),'tree tops')
if __name__=='__main__':
    json.dump(pts,open('scratch/trees.json','w'))
    placed=[];out=collections.defaultdict(list);drop=[]
    def ok(x,y):
        B=(x-20,y-48,x+20,y+2)
        for X,Y in placed:
            if abs(X-x)<36 and abs(Y-y)<44:return False
        for _,X,Y in arches:
            if B[0]<X+19 and B[2]>X-19 and B[1]<Y+19 and B[3]>Y-19:return False
        for _,X,Y in rocks:
            if B[0]<X+15 and B[2]>X-15 and B[1]<Y+3 and B[3]>Y-19:return False
        for A,b,C,D in bonebox:
            if B[0]<C+2 and B[2]>A-2 and B[1]<D+2 and B[3]>b-2:return False
        return True
    sh=sorted([(i,j) for i in range(-14,15,2) for j in range(-10,25,2) ],key=lambda s:math.hypot(s[0],s[1]-6))
    for x,y in pts:
        g=next((k for k,P in floors.items() if ins((x,y),P)),None)
        if not g:drop.append((x,y,'off floor'));continue
        for i,j in sh:
            X,Y=round(x+i),round(y+j)
            if treefits(X,Y,floors[g]) and ok(X,Y):
                placed.append((X,Y));out[g].append((X,Y));break
        else:drop.append((x,y,g))
    print({k:len(v) for k,v in out.items()});print('left out',len(drop),drop)
    s=collections.defaultdict(list)
    def path(g,i,cls,dd,lay='landmarks'):s[g].append(f'<path id="{i}" class="{cls}" data-layer="{lay}" d="{dd}"/>')
    W='rm-s-building'
    for g,x,y in arches:
        n=g[6:]
        path(g,f'arch-{n}-arms',W,' '.join(f'M{x+a*10},{y+b*10} L{x+a*16},{y+b*16}' for a,b in((-1,-1),(1,-1),(1,1),(-1,1))))
        path(g,f'arch-{n}','rm-f-paper '+W,f'M{x-10},{y-10} H{x+10} V{y+10} H{x-10} Z')
        s[g].append(f'<circle id="arch-{n}-middle" class="rm-s-decoration" data-layer="landmarks" cx="{x}" cy="{y}" r="4"/>')
    D='rm-s-decoration'
    def vert(L):return ' '.join(f'M{x-2},{y} L{x+2},{y+1}' for x,y in L)
    g='field-west'
    path(g,'bones-west-ribs',W,'M567,1271 Q571,1268 575,1270 M597,1272 Q594,1269 590,1270 M566,1279 Q582,1274 599,1279 M567,1287 Q582,1282 598,1287 M569,1296 Q573,1293 578,1294 M596,1294 Q592,1291 587,1292 M571,1304 Q574,1301 579,1302 M593,1302 Q590,1299 586,1300')
    path(g,'bones-west-skull','rm-f-paper '+W,'M580,1249 L584,1245 L589,1249 L591,1261 L587,1264 L585,1258 L582,1258 L579,1264 L575,1261 Z')
    path(g,'bones-west-limbs',W,'M550,1232 L553,1250 M555,1254 L562,1268 M567,1318 L560,1338 M603,1309 L609,1328 M611,1332 L619,1345')
    path(g,'bones-west-spine',D,vert([(583,1318),(585,1326),(587,1333),(590,1340),(593,1346),(597,1352),(601,1361),(601,1371)]))
    g='field-south'
    path(g,'bones-south-ribs',W,'M1178,1328 Q1182,1325 1187,1327 M1206,1330 Q1202,1327 1197,1328 M1176,1337 Q1192,1332 1208,1337 M1177,1345 Q1192,1340 1207,1345 M1178,1353 Q1182,1350 1187,1351 M1204,1351 Q1201,1348 1197,1350 M1180,1361 Q1184,1358 1188,1360 M1202,1360 Q1199,1357 1195,1358')
    path(g,'bones-south-limbs',W,'M1177,1377 L1172,1392 M1210,1383 L1203,1403')
    path(g,'bones-south-spine',D,vert([(1189,1381),(1187,1388),(1185,1395),(1187,1409),(1188,1416)]))
    g='field-east'
    path(g,'bones-east-ribs',W,'M1449,790 Q1452,794 1450,798 M1462,789 Q1465,793 1463,798 M1448,817 Q1451,813 1449,809 M1456,819 Q1460,814 1457,808 M1464,818 Q1468,813 1465,807 M1472,817 Q1476,812 1473,806 M1480,815 Q1484,811 1481,805')
    path(g,'bones-east-limbs',W,'M1386,797 L1395,805 L1411,812 M1384,805 L1395,805 M1415,810 L1421,813 L1429,813 L1436,811')
    SZ=[1,.94,1.06,.97,1.04,.92,1.08]
    k=0
    for g,x,y in rocks:s[g].append(f'<use id="rock-{x}-{y}" href="#rm-rock" data-layer="decorations" x="{x-14}" y="{y-18}" width="28" height="20"/>')
    for g in out:
        for x,y in sorted(out[g],key=lambda p:p[1]):
            f=SZ[k%7];k+=1
            s[g].append(f'<use id="tree-{x}-{y}" href="#rm-tree" data-layer="decorations" x="{x-22*f:.1f}" y="{y-50*f:.1f}" width="{44*f:.1f}" height="{52*f:.1f}"/>')
    t=open('decor.svg').read()
    for g,v in s.items():
        t=re.sub(rf'(<g id="{g}"[^>]*>\n)',lambda m:m.group(1)+'\n'.join(v)+'\n',t)
    open('out/decor.svg','w').write(t)
