raise SystemExit("r0 only: out/drawing.svg was edited by hand after this")
from build import *
exec(open('scratch/ledges.py').read())
FLOOR2=unary_union([q for q in polys(ground.buffer(-3.2).buffer(5.2).buffer(-2))])
opened=FLOOR2.union(ground.difference(FLOOR2).intersection(unary_union(TUNNELS)) if TUNNELS else FLOOR2)
R=lambda *p:Polygon(p)
ROCKS=[R((831,760),(834,748),(841,745),(849,752),(854,762),(854,771),(844,773),(836,774),(830,769)),
R((853,718),(857,735),(863,742),(872,742),(878,736),(884,718)),
R((613,1337),(616,1329),(621,1324),(632,1325),(642,1328),(648,1333),(640,1345),(636,1357),(630,1357),(622,1347)),
R((781,762),(788,760),(797,761),(803,766),(803,771),(798,777),(792,780),(786,776),(783,770)),
R((757,789),(759,780),(766,776),(774,778),(780,785),(780,794),(775,801),(765,801),(759,796)),
R((947,800),(955,793),(961,788),(970,786),(979,789),(981,800),(977,812),(968,815),(957,811),(948,808)),
R((999,1190),(1004,1184),(1012,1183),(1021,1180),(1027,1187),(1024,1196),(1025,1204),(1014,1212),(1006,1209),(1001,1201)),
R((663,1269),(675,1267),(683,1275),(682,1284),(672,1289),(662,1286),(660,1277)),
R((578,1301),(584,1294),(599,1294),(607,1299),(609,1313),(601,1320),(591,1321),(586,1314)),
R((936,827),(935,835),(940,844),(950,849),(960,845),(964,835),(960,824),(950,818),(940,820)),
R((1004,1156),(1006,1146),(1019,1142),(1030,1145),(1034,1159),(1029,1172),(1018,1176),(1006,1170)),
R((556,1284),(561,1276),(571,1275),(579,1279),(584,1289),(581,1297),(572,1300),(561,1299),(556,1291))]
rocks=unary_union(ROCKS)
floor=ground.intersection(opened.buffer(0.01)).difference(rocks).difference(high)
floor=rnd(unary_union([p for p in polys(rnd(floor.simplify(0.9))) if p.area>200]).buffer(0))
floor=unary_union([Polygon(p.exterior,[h for h in p.interiors if Polygon(h).area>25]) for p in polys(floor)]).difference(hulls)
g0s=smooth(g0.difference(cutall),2,1)
capl=[]
for h in polys(high):
    if h.area<200: continue
    near=[p for p in polys(g0s.difference(floor.buffer(1.5)).buffer(-1).buffer(1)) if p.intersects(h) and p.area<900]
    capl.append(unary_union([h]+near).buffer(2.6).buffer(-.5))
caps=rnd(unary_union(capl).simplify(0.9)).buffer(0)
land=unary_union([caps]+[r for i,r in enumerate(ROCKS) if i not in(1,2)]).difference(floor)
barsall=unary_union(list(bar.values()))
# ---- passages: floor of the way beyond, only
CTX=[('cave',[(709,1369),(746,1369),(746,1383),(709,1383)]),('cave',[(822,1241),(784,1241),(784,1255),(822,1255)]),
('cave',[(957,1305),(995,1305),(995,1318),(957,1318)]),('cave',[(985,1404),(985,1366),(999,1366),(999,1404)]),('cave',[(1113,1418),(1113,1456),(1127,1456),(1127,1418)]),
('reef',[(477,1304),(462,1295),(438,1292),(438,1336),(462,1332),(477,1320)]),
('reef',[(1249,1080),(1258,1066),(1284,1058),(1288,1080),(1264,1090),(1249,1088)]),
('reef',[(1401,1447),(1413,1448),(1420,1440),(1442,1438),(1442,1468),(1420,1466),(1413,1455),(1399,1454)]),
('un',[(1344,1559),(1378,1559),(1378,1586),(1344,1586)]),('un',[(534,1408),(562,1408),(562,1442),(534,1442)])]
ctx=[(n,Polygon(p)) for n,p in CTX]
open_=unary_union([Polygon(p).buffer(1.6) for n,p in CTX]+[box(703.2,510,710,564),box(1225,506,1262,513.2),box(984,490,1001,497.6)][:2])
UN=[box(640,500,707,667),box(1163,505,1282,773),box(1094,888,1148,957),box(1220,1476,1309,1590),box(1309,1540,1346,1590),box(514,1378,565,1410)]
unreach=lambda g:any(g.intersection(b).length>.8*g.length for b in UN)
def merge(g):
    ls=lines(g)
    if not ls: return []
    m=linemerge(ls); return [l for l in lines(m)]
def seams(g):  # one line per area
    return g
AREAS=[('north-reef','North Reef',box(0,0,2048,812)),('middle-isles','Middle Isles',box(0,812,2048,1070)),
('south-west-shore','South-west Shore',box(0,1070,815,2048)),('south-basin','South Basin',box(815,1070,1225,2048)),('east-shore','East Shore',box(1225,1070,2048,2048))]
def area(g):
    return max(AREAS,key=lambda a:(g.intersection(a[2]).area or g.intersection(a[2]).length))[0]
pieces={}
nf=nw=nl=0
fmt=lambda pts:'M'+' L'.join(f'{round(x)},{round(y)}' for x,y in pts)
def pd(p): return ' '.join(fmt(r.coords[:-1])+' Z' for r in [p.exterior,*p.interiors])
def add(a,layer,cls,d,kind,**kw):
    global nf,nw,nl
    if kind=='floor': nf+=1;i=nf
    elif kind=='ledge': nl+=1;i=nl
    else: nw+=1;i=nw
    x=''.join(f' {k.replace("_","-")}="{v}"' for k,v in kw.items())
    pieces.setdefault(a,[]).append(f'<path id="{kind}-{i}" class="{cls}" data-layer="{layer}"{x} d="{d}"/>')
for p in polys(floor):
    add(area(p),'floor-L0','rm-f-floor_field',pd(p),'floor',fill_rule='evenodd')
for n,h in (('wreck',HULL1),('wreck',HULL2)): add('wrecks','floor-L0','rm-f-floor_built',pd(h),'floor')
add('wrecks','floor-L1','rm-f-floor_built',pd(HULL3),'floor')
for n,b in bar.items():
    q=b if n in('foot','b22') else b.difference(unary_union([floor.buffer(-1),hulls.buffer(-1)]))
    for p in polys(rnd(q)):
        if p.area>12: add('bridges','floor-'+BARS[n][3],'rm-f-floor_built',pd(p),'floor')
for n,p in ctx: add('passages','context','rm-f-floor_field',pd(p),'floor')
def put(a,layer,cls,ls,kind='wall',minlen=3):
    for l in ls:
        if l.length<minlen: continue
        c=list(l.coords); d=fmt(c[:-1])+' Z' if l.is_ring and len(c)>3 else fmt(c)
        kw={'data_unreached':'1'} if unreach(l) else {}
        add(a or area(l),layer,cls,d,kind,**kw)
fb=floor.boundary
hide=unary_union([bar[n] for n in bar if BARS[n][3]=='L1'])
base=fb.difference(barsall).difference(hulls.buffer(0.3)).difference(open_)
for l in merge(base):
    ring=l.is_ring
    if ring or l.length<900: put(None,'walls','rm-s-wall',[l])
    else:
        parts=[]
        for a in AREAS: put(a[0],'walls','rm-s-wall',merge(l.intersection(a[2])))
def reachout(l):
    if l.is_ring: return l
    c=list(l.coords); o=unary_union([fb,LineString([(0,0),(1,1)])])
    for i in (0,-1):
        q=Point(c[i]); n=shapely.ops.nearest_points(fb,q)[0]
        if .5<q.distance(n)<16: c=([(n.x,n.y)]+c) if i==0 else c+[(n.x,n.y)]
    return LineString(c)
put(None,'walls','rm-s-wall',[reachout(l) for l in merge(land.boundary.difference(floor.buffer(0.6)).difference(void.buffer(2)).difference(barsall).difference(hulls)) if l.length>6])
put(None,'walls-hidden','rm-s-wall',merge(fb.intersection(hide)))
put('wrecks','walls','rm-s-wall_built',merge(unary_union([h.boundary for h in (HULL1,HULL2,HULL3)]).difference(barsall)))
put('wrecks','walls','rm-s-wall_built',[LineString(r) for r in RAILS],'ledge')
for n,(c,w,t,l) in BARS.items():
    L=LineString(c); solid=hulls if n=='foot' else unary_union([floor.buffer(0.2),hulls,ctx[6][1]])
    b=bar[n]; ends=unary_union([Point(L.coords[0]).buffer(w/2-.8),Point(L.coords[-1]).buffer(w/2-.8)])
    side=[s for s in merge(b.boundary.difference(ends))]
    if n!='foot': side=[q for s in side for q in merge(s.difference(solid)) ]
    put('bridges','walls','rm-s-wall_built',side)
put(None,'walls','rm-s-wall',[LineString(l) for l in EXTRA])
for c,l in LEDGES: put(None,'walls',c,[LineString(l)],'ledge')
names=dict((a[0],a[1]) for a in AREAS)|{'wrecks':'The Wrecks','bridges':'Plank Bridges','passages':'Ways to the Other Maps'}
src=open('drawing.svg').read(); head=src[:src.index('</defs>')+7]
out=head+'\n'+''.join(f'<g id="{a}" data-name="{n}">\n'+'\n'.join(pieces.get(a,[]))+'\n</g>\n' for a,n in names.items() if pieces.get(a))+'</svg>\n'
open('out/drawing.svg','w').write(out)
print(nf,nw,nl,'floors',[(round(p.area),*[round(v) for v in p.bounds]) for p in polys(floor)])
