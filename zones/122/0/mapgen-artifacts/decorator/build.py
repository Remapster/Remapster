import re,math,json
W=2048
src=open('drawing.svg').read()
out=re.sub(r'(<g id="[^"]+" data-name="[^"]+">)\n(?:<(?!/g).*\n)*(</g>)',r'\1\n\2',open('out/decor.svg').read())
G={}
def add(a,s): G.setdefault(a,[]).append(s)
area=None
for l in src.splitlines():
    m=re.match(r'<g id="([^"]+)"',l)
    if m: area=m[1]
    m=re.match(r'<path id="(wall-[^"]+)" class="rm-s-water_edge".* d="([^"]+)"',l)
    if m: add(area,f'<path id="water.{m[1][5:].replace(".","-")}" data-layer="water" class="rm-f-pond" d="{m[2]}"/>')
f=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.')
def path(pts,close=False): return 'M'+' L'.join(f'{f(x)} {f(y)}' for x,y in pts)+(' Z' if close else '')
def curve(p):
    q=[p[0]]+p+[p[-1]];o=f'M{f(p[0][0])} {f(p[0][1])}'
    for i in range(1,len(q)-2):
        a,b,c,d=q[i-1:i+3]
        o+=f' C{f(b[0]+(c[0]-a[0])/6)} {f(b[1]+(c[1]-a[1])/6)} {f(c[0]-(d[0]-b[0])/6)} {f(c[1]-(d[1]-b[1])/6)} {f(c[0])} {f(c[1])}'
    return o
mir=lambda pts:[(W-x,y) for x,y in pts]
def both(area,id,layer,cls,pts):
    for s,p in (('west',pts),('east',mir(pts))):
        a=area if area in('surroundings','causeway') else f'{area}-{s}'
        add(a,f'<path id="{id}-{s}" data-layer="{layer}" class="{cls}"{' data-unreached="1"' if area=='surroundings' else ''} d="{curve(p) if area=='surroundings' and id not in ('terrace-8',) else path(p)}"/>')
# terrace edges the game map draws
T=[[(503,845),(480,867),(455,895),(430,928)],[(404,955),(390,977),(372,1000),(353,1041)],
 [(998,874),(950,874),(905,879),(856,890)],[(783,913),(743,929)],
 [(649,993),(605,1032),(560,1095),(520,1152),(499,1196),(486,1230)],[(468,1305),(462,1362)],
 [(998,1066),(950,1067),(915,1071),(880,1081)],[(998,1144),(983,1144),(983,1190)],[(609,1316),(636,1322)]]
for i,p in enumerate(T,1): both('surroundings',f'terrace-{i}','decorations','rm-s-decoration',p)
both('surroundings','skyline','decorations','rm-s-decoration',[(832,437),(857,442),(873,457),(903,468)])
# rotunda dais
for s,x in(('west',340),('east',1708)): add('junction-'+s,f'<circle id="dais-{s}" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="{x}" cy="869" r="11"/>')
# stairs
def flight(area,id,a,b,l0,l1,r0,r1,step=5):
    L=math.dist(a,b);d=((b[0]-a[0])/L,(b[1]-a[1])/L);n=(-d[1],d[0]);k=round(L/step)
    for i in range(k+1):
        t=i/k;c=(a[0]+d[0]*L*t,a[1]+d[1]*L*t);l=l0+(l1-l0)*t;r=r0+(r1-r0)*t
        both(area,f'{id}-{i+1}','stairs','rm-s-stair',[(c[0]+n[0]*l,c[1]+n[1]*l),(c[0]+n[0]*r,c[1]+n[1]*r)])
flight('hall-north','stair-a',(408,741),(450.5,709.5),-4.5,-6.5,10,8)
flight('hall-north','stair-b',(606.4,698.4),(651,680),-5,-8,4.5,4.5)
flight('hall-south','stair-c',(203,1004),(226,959.5),-2.5,-2.5,11,11)
flight('hall-south','stair-d',(223.5,1163),(215.8,1214),-5,-3,5,8)
def tun(id,a0,a1,b0,b1,t0,t1,k):
    for i in range(k+1):
        t=t0+(t1-t0)*i/k;g=lambda p,q:(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t)
        both('junction',f'{id}-{i+1}','stairs','rm-s-stair',[g(a0,a1),g(b0,b1)])
tun('stair-e',(488,824),(527,864),(509,808),(545,850),.2,.97,8)
tun('stair-f',(324,1024),(371,1054),(313,1047),(361,1074),.15,.97,9)
# fountain
def C(s,R,r):
    y=lambda q:math.sqrt(q*q-144); x=1024+12*s;w=1 if s>0 else 0
    return f'M{x} {f(762-y(R))} A{R} {R} 0 0 {w} {x} {f(762+y(R))} L{x} {f(762+y(r))} A{r} {r} 0 0 {1-w} {x} {f(762-y(r))} Z'
def arc(s,R):
    y=math.sqrt(R*R-144);x=1024+12*s
    return f'M{x} {f(762-y)} A{R} {R} 0 0 {1 if s>0 else 0} {x} {f(762+y)}'
for n,s in(('west',-1),('east',1)):
    add('causeway',f'<path id="fountain-{n}" data-layer="landmarks" class="rm-f-paper rm-s-building" d="{C(s,45,24)}"/>')
    add('causeway',f'<path id="fountain-ring-{n}" data-layer="landmarks" class="rm-s-decoration" d="{arc(s,38)}"/>')
# gate of the Hall of the Gods
L=[(1012,596),(980,588),(919,566),(905,556),(894,528),(899,522),(920,531),(950,536),(976,534),(990,531),(998,519),(1010,494),(1014,464)]
arch=[(1012,596),(1011,562),(1016,546)]
body=L+[(1024,376)]+mir(L)[::-1]
hole=mir(arch)+[(1024,534)]+arch[::-1]
add('causeway',f'<path id="gate-fill" data-layer="landmarks" class="rm-f-paper" d="{path(body+hole,True)}"/>')
add('causeway',f'<path id="gate-outline" data-layer="landmarks" class="rm-s-building" d="{path(body)}"/>')
add('causeway',f'<path id="gate-arch" data-layer="landmarks" class="rm-s-building" d="{path(arch+[(1024,534)]+mir(arch)[::-1])}"/>')
both('causeway','gate-wing','landmarks','rm-s-decoration',[(920,531),(917,549),(919,566)])
for s,g in(('west',lambda p:p),('east',mir)):
    p=[(988,532),(977,554),(964,586),(967,620),(977,594),(985,570),(992,548)]
    add('causeway',f'<path id="gate-buttress-{s}" data-layer="landmarks" class="rm-f-paper rm-s-building" d="{path(g(p),True)}"/>')
both('causeway','gate-lancet','landmarks','rm-s-decoration',[(992,548),(1001,564),(1002,589)])
both('causeway','gate-ramp','landmarks','rm-s-decoration',[(1011,602),(1014,620),(1015,646)])
for a,s in G.items(): out=re.sub(rf'(<g id="{a}" [^>]*>\n)',lambda m:m[1]+'\n'.join(s)+'\n',out)
open('out/decor.svg','w').write(out)
j=json.load(open('out/labels.json'))
for l in j['labels']:
    if 'Zi' in l['label']['text']:
        l['arrow'].update(gap=68,length=48);l['label'].update(offset=[0,140],wrap=560);l['note']='exits: z3e0; gamemap: printed at (1024, 1631)'
    else:
        l['arrow'].update(gap=220,length=48);l['label'].update(offset=[0,-288],wrap=460);l['note']='exits: z3e2; gamemap: printed at (1024, 492). It lies across the spire of the gate there, so name and arrow stand above the spire (L-02)'
json.dump(j,open('out/labels.json','w'),indent=2)
