import re,math,json
G={k:[] for k in['northwest-island','north-island','west-island','southwest-island','southeast-island','ruin']}
def poly(pts): return 'M'+' L'.join(f'{x},{y}' for x,y in pts)+' Z'
def add(g,s): G[g].append(s)
def grass(g,i,pts): add(g,f'<path id="{i}" data-layer="decorations" class="rm-f-vegetation" d="{poly(pts)}"/>')
def T(ox,oy,l): return [(round(ox+x/3),round(oy+y/3)) for x,y in l]
sw=lambda l:T(460,1120,l); se=lambda l:T(1120,1080,l); nw=lambda l:T(540,500,l)
A=[(735,455),(830,465),(905,500),(920,570),(950,610),(940,660),(890,680),(872,712),(838,690),(850,650),(790,650),(770,600),(725,580),(708,520)]
B=[(750,1080),(800,1080),(850,1060),(885,1030),(902,1070),(890,1100),(912,1140),(910,1200),(885,1255),(840,1282),(800,1240),(748,1205),(745,1130)]
C=[(900,230),(1045,235),(1040,295),(1080,365),(1035,385),(1000,365),(960,397),(905,390),(835,355),(832,320),(880,270)]
grass('southwest-island','grass-1',sw(A)); grass('southwest-island','grass-2',sw(B))
grass('southwest-island','grass-3',sw([(1270,970),(1280,1020),(1255,1065),(1190,1070),(1210,1030)]))
grass('southeast-island','grass-4',se(C)); grass('southeast-island','grass-5',[(x+640,y-192) for x,y in sw(B)])
grass('southeast-island','grass-6',se([(210,165),(222,215),(190,255),(130,250),(150,215)]))
grass('northwest-island','grass-7',nw([(575,95),(580,150),(548,188),(485,190),(520,140)]))
grass('northwest-island','grass-8',nw([(350,290),(410,290),(425,330),(375,360),(360,325)]))
sizes={'tree':(44,52,22,50),'palm':(48,52,24,50),'tuft':(24,16,12,15)}
n=[0]
def st(g,k,x,y,mir=False,f=None):
    w,h,ax,ay=sizes[k]; f=f or [1,.92,1.06,.95,1.08][n[0]%5]; n[0]+=1
    r=lambda v:round(v*f,1)
    t=f' transform="translate({2*x} 0) scale(-1 1)"' if mir else ''
    add(g,f'<use id="{k}-{n[0]}" data-layer="decorations" href="#rm-{k}" x="{round(x-ax*f,1)}" y="{round(y-ay*f,1)}" width="{r(w)}" height="{r(h)}"{t}/>')
TREES={'northwest-island':[(700,547),(725,561),(670,618),(616,640)],
'west-island':[(762,980),(708,1040),(692,1086)],
'southwest-island':[(752,1204),(894,1192),(728,1306),(760,1318),(738,1342),(683,1296),(790,1350),(708,1420),(650,1440),(676,1500),(757,1516),(556,1482),(530,1502),(560,1545),(879,1470)],
'southeast-island':[(1168,1160),(1198,1166),(1285,1196),(1350,1254),(1486,1190),(1362,1294),(1390,1297),(1356,1324),(1386,1330),(1410,1198),(1442,1202),(1478,1305),(1567,1184),(1290,1442)]}
for g,l in TREES.items():
    for i,(x,y) in enumerate(sorted(l,key=lambda p:p[1])): st(g,'tree',x,y,i%2==1)
st('southeast-island','palm',1423,1182); st('southeast-island','palm',1454,1182,True)
# ruin pillars
P=[(271,967),(271,1024),(327,1024),(683,908),(683,967),(655,1024),(683,1024),(711,1024),(741,1024),(770,1024),(683,1082),(681,1138),(318,1158),(491,1158),(578,1158),(578,1217),(635,1217),(491,1254),(578,1254),(636,1254),(376,1254),(433,1254),(491,1352),(578,1352),(578,1294),(636,1294)]
for i,(x,y) in enumerate(T(540,500,P)): add('ruin',f'<rect id="pillar-{i+1}" data-layer="decorations" class="rm-f-ink_deco" x="{x-3}" y="{y-3}" width="6" height="6"/>')
# spire and its land
def smooth(l): return f'M{l[0][0]},{l[0][1]} '+' '.join(f'Q{a[0]},{a[1]} {(a[0]+b[0])//2},{(a[1]+b[1])//2}' for a,b in zip(l[1:-1],l[2:]))+f' L{l[-1][0]},{l[-1][1]}'
land=[(1173,790),(1170,800),(1165,808),(1165,820),(1152,834),(1142,836),(1140,846),(1108,847),(1102,836),(1096,822),(1086,814),(1068,815),(1058,826),(1058,840),(1072,855),(1096,858),(1108,872),(1108,890),(1102,906),(1115,925),(1130,944),(1138,958),(1156,964),(1172,972),(1175,990),(1163,1000),(1160,1030),(1172,1042),(1196,1042),(1208,1030),(1206,1002),(1194,990),(1197,972),(1212,964),(1230,958),(1238,944),(1254,925),(1266,906),(1260,890),(1260,872),(1272,858),(1296,855),(1310,840),(1310,826),(1300,815),(1282,814),(1272,822),(1266,836),(1260,847),(1228,846),(1226,836),(1216,834),(1203,820),(1203,808),(1198,800),(1194,790)]
add('north-island','<path id="spire-land" data-layer="landmarks" data-unreached="1" class="rm-s-decoration" d="'+smooth(land)+'"/>')
def ring(r,k,off=0): return [(round(1184+r*math.sin(math.radians(360/k*i+off))),round(896-r*math.cos(math.radians(360/k*i+off)))) for i in range(k)]
add('north-island',f'<path id="spire" data-layer="landmarks" class="rm-f-paper rm-s-building" d="{poly(ring(61,16))}"/>')
add('north-island',f'<path id="spire-ring" data-layer="landmarks" class="rm-s-building" d="{poly(ring(45,16))}"/>')
a,b=ring(45,8),ring(24,8)
add('north-island','<path id="spire-ribs" data-layer="landmarks" class="rm-s-building" d="'+' '.join(f'M{p[0]},{p[1]} L{q[0]},{q[1]}' for p,q in zip(a,b))+'"/>')
add('north-island',f'<path id="spire-core" data-layer="landmarks" class="rm-s-building" d="{poly(b)}"/>')
s=open('out/decor.svg').read()
for g,l in G.items(): s=re.sub(rf'(<g id="{g}"[^>]*>\n).*?(</g>)',lambda m:m[1]+'\n'.join(l)+'\n'+m[2],s,flags=re.S)
open('out/decor.svg','w').write(s)
d=json.load(open('out/labels.json')); e=d['labels'][0]
e['arrow'].update(gap=54,length=30)
e['label']=dict(align='left',offset=[92,160],text='Spire of Mea',valign='middle',wrap=320)
e['note']='exits: the name of z0k0; stands beside the tower the exit leads to, as the first place lay on the tower'
json.dump(d,open('out/labels.json','w'),indent=2)
