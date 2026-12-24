exec(open('scratch/build.py').read().replace("__name__=='__main__'","False"))
tr=[]
for m in re.finditer(r'<path id="(wall-t\w+)"[^>]*? d="([^"]+)"',open('walls.svg').read()):
    c=[tuple(map(float,q.split(','))) for q in re.findall(r'[-\d.]+,[-\d.]+',m[2])]
    if len(c)>1: tr.append((m[1],LineString(c)))
used=set()
def tid(line):
    b=line.buffer(4.5); best=max(((t.intersection(b).length/1.0,i) for i,t in tr if i not in used),default=(0,''))
    if best[0]>8: used.add(best[1]); return best[1]
    return None
n=[0]; items={}
def add(area,layer,cls,line=None,poly=None,ident=None,extra=''):
    if poly is not None:
        for g in getattr(poly,'geoms',[poly]):
            if g.geom_type!='Polygon' or g.area<3: continue
            d=' '.join('M'+' L'.join(f'{x:.0f},{y:.0f}' for x,y in list(r.coords)[:-1])+' Z' for r in [g.exterior,*g.interiors])
            n[0]+=1; items.setdefault(area,[]).append(f'<path id="floor-{n[0]}" class="{cls}" data-layer="{layer}" d="{d}"/>')
        return
    pts=[]
    for x,y in line.coords:
        p=(round(x),round(y))
        if not pts or pts[-1]!=p: pts.append(p)
    if len(pts)<2: return
    ln=LineString(pts)
    i=ident or tid(ln)
    if not i: n[0]+=1; i=f'wall-{n[0]}'
    closed=pts[0]==pts[-1]
    d='M'+' L'.join(f'{x},{y}' for x,y in (pts[:-1] if closed else pts))+(' Z' if closed else '')
    items.setdefault(area,[]).append(f'<path id="{i}" class="{cls}" data-layer="{layer}" d="{d}"/>')
def area(p):
    x,y=p.x,p.y
    if x<533: return 'castle-bridge'
    if x<728: return 'crevasse-field'
    if x<800 and y<952: return 'west-ledge'
    if y<920 and x<1085: return 'north-plateau'
    if x>1240 and y>1085: return 'beaucedine-road'
    if x>1200 or y<825: return 'east-cliffs'
    if y>1155 and x<960: return 'southern-loop'
    return 'snowfield'
allt=unary_union(list(TUN.values())); allc=unary_union(list(CTX.values()))
way=Polygon([(759,840),(795,840),(795,860),(774,854),(762,853),(759,852)])
CTX['uleguerand']=way
allc=unary_union(list(CTX.values()))
main=F.difference(allt).difference(allc)
R=lambda g: shapely.set_precision(g,1)
add('snowfield','floor-L0','rm-f-floor_field',poly=R(main))
for k,b in TUN.items(): add('tunnels','floor-L0','rm-f-paper',poly=R(F.intersection(b)))
for k,b in CTX.items(): add(k+'-exit','context','rm-f-floor_field',poly=R(F.intersection(b)))
add('castle-bridge','floor-L0','rm-f-floor_built',poly=box(514,939,534,950))
add('castle-exit','context','rm-f-floor_built',poly=box(466,939,514,950))
add('castle-bridge','walls','rm-s-wall_built',line=LineString([(514,939),(534,939)]),ident='wall-t11ece'); used.add('wall-t11ece')
add('castle-bridge','walls','rm-s-wall_built',line=LineString([(514,950),(534,950)]))
# floor boundary -> walls
bound=[F.exterior,*F.interiors]
skipw=unary_union([allt.buffer(0),allc.buffer(.6),LineString([(533.5,939.5),(533.5,949.5)]).buffer(1.2)])
CUTS=[box(727,850,728,1050),box(800,800,801,1100),box(1084,780,1085,1300),box(1240,800,1241,1200),box(850,1158,960,1159),box(966,830,967,1300),box(520,950,1240,951)]
for r in bound:
    l=LineString(r.coords); op_=l.difference(skipw); 
    op_=linemerge(op_) if op_.geom_type=='MultiLineString' else op_
    for q in getattr(op_,'geoms',[op_]):
        if q.length<1: continue
        parts=[q]
        if q.length>300:
            # split at vertices, about every 200 px, so that a line stays easy to handle
            c=list(q.coords); parts=[]; cur=[c[0]]; L=0; tot=max(1,round(q.length/160)); step=q.length/tot
            for a,b in zip(c,c[1:]):
                cur.append(b); L+=math.dist(a,b)
                if L>=step and b!=c[-1]: parts.append(LineString(cur)); cur=[b]; L=0
            if len(cur)>1: parts.append(LineString(cur))
        for p in parts: add(area(p.interpolate(.5,normalized=True)),'walls','rm-s-wall',line=p)
    for k,b in TUN.items():
        t=l.intersection(b); t=linemerge(t) if t.geom_type=='MultiLineString' else t
        for q in getattr(t,'geoms',[t]):
            if q.geom_type=='LineString' and q.length>4: add('tunnels','walls','rm-s-trail',line=q)
LS=LineString
def tie(pts,d=5):
    pts=[tuple(p) for p in pts]
    for i in (0,-1):
        p=Point(pts[i]); b=min(bound,key=lambda q:q.distance(p))
        if 0<b.distance(p)<=d:
            v=min(b.coords,key=lambda c:p.distance(Point(c)))
            if p.distance(Point(v))>d+1: v=b.interpolate(b.project(p)).coords[0]
            pts[i]=(round(v[0]),round(v[1]))
    return pts
NORTH=[(748,852),(754,854),(758,851),(762,853),(774,854)]
def led(area_,pts,layer='walls',cls='rm-s-wall',snap=True):
    # an end near the floor's edge or a mesa goes onto it
    pts=tie(pts)
    add(area_,layer,cls,line=LS(pts))
led('west-ledge',[(727,883),(725,892),(725,900),(727,906),(729,912),(727,919),(727,928),(726,936),(724,942),(726,950),(729,956),(727,966),(731,973),(733,981),(727,986),(726,994),(731,999),(733,1005),(731,1012),(730,1020),(730,1031)])
led('west-ledge',[(747,866),(748,871),(752,877),(747,886),(748,893),(745,901),(750,909),(746,917),(745,928),(751,935),(757,944),(764,950),(772,950),(780,944),(787,938),(791,930),(791,921),(795,918),(808,914),(816,917),(832,917),(842,920),(853,918),(872,918),(877,912),(875,900),(875,888),(879,876),(876,864),(874,853)])
led('west-ledge',[(750,862),(757,861),(758,868),(764,871),(762,883),(764,896),(761,908)])
led('west-ledge',NORTH)
led('west-ledge',[(757,861),(757,854)],layer='walls-hidden')
led('north-plateau',[(885,853),(886,866),(889,878),(884,889),(886,900),(884,909),(889,917),(900,919),(906,926)])
led('north-plateau',[(982,952),(1000,949),(1008,942),(1014,930),(1017,919),(1033,918),(1037,909),(1035,899),(1037,888),(1032,877),(1034,865),(1032,853)])
led('north-plateau',[(1017,919),(1010,915),(1002,911)])
led('north-plateau',[(1046,853),(1045,862),(1041,872),(1045,886),(1047,897),(1043,908),(1046,917),(1057,919),(1064,914),(1077,906),(1080,896),(1077,880),(1080,870),(1080,857),(1092,851),(1104,844),(1110,839),(1112,825),(1119,822),(1124,822)])
o='outer-cliffs'
def far(*pts): add(o,'walls','rm-s-wall',line=LS(tie(pts) if pts[0]!=pts[-1] else pts))
def fol(L,*v,join=(),pre=()): add(o,'walls','rm-s-wall',line=LS(tie([*pre,*follow(L,v,1.0),*join]) if v[0]!=v[-1] else follow(L,v,1.0)))
far((1056,649),(1062,652),(1068,655),(1070,660),(1077,667),(1079,673),(1075,683),(1068,685),(1060,693),(1055,695),(1049,692),(1044,690),(1042,684),(1034,676),(1033,672))
a=follow(57,[(1001,706),(1028,726),(1088,726),(1126,694)],1.0); b=follow(57,[(1148,693),(1182,726),(1215,726),(1268,675)],1.0)
far(*a,*b)
far((1024,745),(1033,747),(1041,752),(1044,759),(1047,767),(1044,778),(1040,785),(1032,788),(1024,791),(1015,788),(1008,785),(1004,778),(1001,768),(1003,758),(1008,750),(1015,747),(1024,745))
far((1024,757),(1031,759),(1034,764),(1034,772),(1031,777),(1024,779),(1017,776),(1014,771),(1014,763),(1018,759),(1024,757))
far((809,800),(812,806),(819,812),(820,818),(827,822),(833,823),(840,820),(847,816),(853,819),(859,823))
far((868,822),(874,814),(884,811),(892,810),(902,810),(907,807),(913,811),(918,814),(927,810),(938,814),(945,810),(951,805),(951,797),(947,790),(941,785),(938,780),(931,777))
far((735,809),(727,812),(722,820),(715,827),(713,834),(718,842),(725,846),(733,843),(745,843),(757,842),(759,832))
#add(o,'walls','rm-s-wall',line=LS(follow(52,[(735,810),(714,834),(728,846),(745,843),(757,841),(759,833)],1.0)))
ring_=LS(follow(37,[(1136,979),(1098,1000),(1046,968),(1079,952),(1136,979)],1.0))
outer=min((LineString(h) for h in F.interiors),key=lambda h:h.distance(Point(1143,990)))
q=ring_.difference(outer.buffer(3.2)); q=linemerge(q) if q.geom_type=='MultiLineString' else q
for g in getattr(q,'geoms',[q]):
    print('mesa',g.length,g.coords[0],g.coords[-1])
    if g.length>25: far(*g.coords)
fol(37,(1152,905),(1166,920),(1152,938),(1139,920),(1152,905))
fol(37,(1147,855),(1177,842),(1205,843),(1213,823),(1245,759),(1280,727),(1316,765),(1320,792),(1318,838),(1289,860),(1292,905),(1313,919),(1333,900))
fol(29,(1271,991),(1250,970),(1235,1000),(1207,1020),(1206,1040),(1255,1050),(1290,1088),(1312,1110),(1350,1108),(1366,1091))
fol(29,(1337,940),(1345,937),(1367,959))
far((1330,979),(1337,980),(1344,983))
far(*follow(29,[(1098,1279),(1125,1258)],1.0),*follow(29,[(1148,1257),(1165,1235),(1215,1193),(1238,1230),(1217,1270)],1.0))
fol(29,(1290,1279),(1344,1225),(1366,1246))
fol(51,(991,1270),(971,1240),(973,1210),(990,1194),(1020,1194),(1047,1218))
far((1034,1237),(1038,1229),(1048,1227),(1050,1224),(1060,1227),(1068,1230),(1075,1238),(1079,1248),(1074,1256),(1070,1264),(1063,1269),(1056,1271))
far((1047,1218),(1050,1224))
k1=follow(52,[(809,1087),(820,1076),(845,1076)],1.0); k2=follow(52,[(873,1115),(877,1150),(870,1175),(830,1174),(809,1153)],1.0)
e_=min(F.exterior.coords,key=lambda c:math.dist(c,(856,1080))); print('meets',e_)
far(*k1,(851,1078),e_,(852,1087),(849,1093),(848,1098),(852,1106),(858,1109),(866,1110),*k2)
fol(52,(809,1311),(832,1290),(854,1312),(850,1320),join=[(844,1328),(838,1332),(832,1334)])
far((873,1344),(876,1338),(881,1334),*follow(52,[(889,1324),(905,1318),(928,1290),(950,1311)],1.0))
fol(52,(746,1022),(760,1010),(781,1035),(760,1048),(738,1079),(714,1058),(740,1045),(745,1035),(746,1022))
fol(49,(936,949),(951,956),(967,973),(982,964))
far((583,1110),(585,1104),(589,1101),(597,1100),(601,1097),(609,1097),(615,1100),(629,1100),(635,1097),(641,1097),(648,1100),(653,1104),(653,1108),(660,1113),(663,1120),(660,1127),(653,1133),(652,1138),(646,1140),(640,1143))
src=open('drawing.svg').read()
body=''.join(f'<g id="{k}" data-name="{k.replace("-"," ").capitalize()}">\n'+'\n'.join(v)+'\n</g>\n' for k,v in items.items())
open('out/drawing.svg','w').write(src.replace('</svg>',body+'</svg>'))
print({k:len(v) for k,v in items.items()})
ids=re.findall(r'<path id="([^"]+)"',body); print('dups',[i for i in set(ids) if ids.count(i)>1])
