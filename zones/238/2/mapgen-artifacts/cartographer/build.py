import re,sys
from shapely.geometry import Polygon
src=open('walls.svg').read()
def T(i):
    t=[m for m in re.findall(r'<path[^>]*>',src) if f'id="wall-{i}"' in m][0]
    return [tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',re.search(r' d="([^"]*)"',t).group(1))]
def sl(p,a,b): # inclusive slice between two points
    i,j=p.index(a),p.index(b); return p[i:j+1]
out={}
order=[('grove-north','Gingerberry Grove, north'),('grove-south','Gingerberry Grove, south'),('lake-way','Way along the lake'),('port-way','Way to Port Windurst'),('north-way','Way north'),('walkways','Walkways'),('huts','Huts on the lake'),('rhinostery','Rhinostery'),('shore','Lake shore')]
for a,_ in order: out[a]=[]
def d(p,z=False): return 'M'+' L'.join(f'{x},{y}' for x,y in p)+(' Z' if z else '')
def L(area,id,p,cls='rm-s-wall',layer='walls',z=False,extra=''):
    out[area].append(f'<path id="{id}" class="{cls}" data-layer="{layer}" d="{d(p,z)}"{extra}/>'); return p
nf=[0]
def F(area,p,kind='field',layer='floor-L0',extra=''):
    q=[]
    for x in p:
        if not q or q[-1]!=x: q.append(x)
    if q[0]==q[-1]: q.pop()
    pg=Polygon(q); assert pg.is_valid,(area,id,pg)
    nf[0]+=1
    out[area].append(f'<path id="floor-{nf[0]}" class="rm-f-floor_{kind}" data-layer="{layer}" d="{d(q,True)}"{extra}/>')
B='rm-s-wall_built'; R=lambda p:p[::-1]
# --- grove, north and lake way: outer (north/east) line
g1=L('grove-north','wall-t3f778',T('t3f778'))
e=T('te161f'); e=[(632,685)]+e[1:]
k=e.index((538,928))
g2=L('grove-north','wall-te161f',e+[(730,1041)])
g3=L('lake-way','wall-td30a4',T('td30a4')[:-1]+[(832,979)])
# west line
w1=L('grove-north','wall-t6ac21',[(471,873),(458,870),(448,864)]+T('t6ac21')[2:]+[(457,795),(473,783)])
w2=L('grove-north','wall-t5c1d1',[(499,941)]+T('t5c1d1')[1:])
w3=L('grove-north','wall-t4e927',sl(T('t4e927'),(499,941),(529,1004))+[(539,1018)])
w4=L('grove-south','wall-tf13e5',T('tf13e5'))
w5=L('grove-south','wall-ta8672',[(374,1273)]+T('ta8672')+[(429,1183)])
w6=L('grove-south','wall-t3e47a',T('t3e47a'))
w7=L('grove-south','wall-t43af3',T('t43af3')+[(503,1465)])
w8=L('grove-south','wall-t019fa',T('t019fa')+[(568,1318),(551,1329)])
c=T('t7ca17'); w9=L('grove-south','wall-t7ca17',[(635,1063)]+c[:c.index((530,1178))+1]+[(529,1184)])
p=T('t91733')
s1=sl(p,(635,1063),(1013,1133))+[(1012,1149)]
L('lake-way','wall-t91733',s1)
beyondW=[(1012,1149)]+sl(p,(1011,1184),(925,1241))
a=T('ta0879')
i=a.index((1040,1133)); e1=[(1088,1066)]+a[:i+1]+[(1041,1149)]
L('port-way','wall-ta0879',e1)
beyondE=[(1041,1149)]+a[i+1:]+[(1007,1248)]+R(sl(T('t23dfc'),(909,1376),(995,1255)))
t5=T('t5e9b5')
if t5[0][1]>t5[-1][1]: t5=R(t5)
beyondW+=[q for q in t5 if q[1]<1360]+[(880,1376)]
# floors
seamW=(832,1030)
ring=g1[::1]+g2[1:]
b=p.index(seamW)
lake=g3; il=[(832,979),(829,996),(834,1012),seamW]
F('grove-north', g1+g2[1:]+g3[1:]+il[1:]+R(p[:b])+w9[1:]+w8[1:]+w7[1:]+w6[1:]+w5[1:]+w4[1:]+R(w3)[1:]+R(w2)[0:0]+w2[1:]+w1[1:])
sS=[(1011,1069),(1026,1074),(1044,1066),(1062,1069)]
quay=[(832,979),(960,979),(973,992),(1040,992),(1050,994),(1059,998),(1074,1008),(1085,1030),(1088,1046),(1088,1066)]
F('lake-way', quay+a[:a.index((1062,1069))]+R(sS)+R(sl(p,seamW,(1011,1069)))[1:],'built')
F('port-way', sS+a[a.index((1062,1069))+1:i+1]+[(1041,1149),(1012,1149)]+R(sl(p,(1011,1069),(1013,1133)))[:-1])
F('port-way', beyondW+R(beyondE)[0:],layer='context',extra=' data-covered="no"')
# quay edge, open at the jetties and walkways
L('lake-way','wall-t78026-q1',[(832,979),(866,979)],B)
L('lake-way','wall-t78026-q2',[(876,979),(930,979)],B)
L('lake-way','wall-t78026-q3',[(940,979),(960,979),(973,992),(994,992)],B)
L('lake-way','wall-t78026-q4',[(1004,992),(1040,992)],B)
L('lake-way','wall-t6eb35-q',[(1059,998),(1074,1008),(1085,1030),(1088,1046)],B)
# way north
nw=[(1076,735),(1081,748),(1087,753),(1091,764)]; ne=[(1098,735),(1106,746),(1110,762),(1110,767)]
L('north-way','wall-t7b572-w',nw); L('north-way','wall-t7b572-e',ne)
F('north-way',nw+R(ne))
F('north-way',[(1076,735),(1064,720),(1057,708),(1059,686),(1089,686),(1087,710),(1098,735)],layer='context',extra=' data-covered="no"')
# walkways
L('walkways','wall-t7b572',[(1091,764),(1091,805),(1040,856),(1040,992)],B)
L('walkways','wall-t7d956',[(1110,767),(1110,805),(1212,907),(1212,966)],B)
L('walkways','wall-t6eb35-i',[(1059,998),(1059,864),(1101,822),(1194,915),(1194,966)],B)
F('walkways',[(1091,764),(1091,805),(1040,856),(1040,992),(1050,994),(1059,998),(1059,864),(1101,822),(1194,915),(1194,966),(1212,966),(1212,907),(1110,805),(1110,767)],'built')
L('walkways','wall-t35b1d',[(1088,1046),(1190,1046)],B); L('walkways','wall-t7d3ab',[(1088,1066),(1190,1066)],B)
F('walkways',[(1088,1046),(1190,1046),(1190,1066),(1088,1066)],'built')
bd=[(1344,1046)]+T('tbd379')[1:-1]+[(1344,1066)]
L('walkways','wall-tbd379',bd,B); F('walkways',bd,'built')
# huts: plain floor under the gold, jetties
def oval(i): return T(i)
for i,jx,y0,y1 in (('t1be79',866,966,979),('tcf264',930,964,979),('t4d44d',994,980,992)):
    F('huts',oval(i),'built')
    F('huts',[(jx,y0),(jx+10,y0),(jx+10,y1),(jx,y1)],'built')
    L('huts',f'wall-{i}-jw',[(jx,y0+2),(jx,y1)],B); L('huts',f'wall-{i}-je',[(jx+10,y0+2),(jx+10,y1)],B)
F('huts',[(893,924),(915,924),(915,942),(893,942)],'built')
L('huts','wall-t74c7e',[(893,924),(915,924)],B); L('huts','wall-t16628',[(893,942),(915,942)],B)
# rhinostery island
r1=[(1190,1046),(1190,1030),(1178,1018),(1178,970),(1182,966),(1194,966)]
r2=[(1212,966),(1318,966),(1331,970),(1341,979),(1344,992),(1344,1046)]
r3=[(1344,1066),(1344,1082),(1357,1094),(1357,1146),(1351,1152),(1338,1152),(1338,1180),(1328,1190),(1284,1190),(1274,1180),(1274,1171),(1221,1171),(1216,1166),(1216,1152),(1203,1149),(1194,1139),(1190,1126),(1190,1066)]
for n,q in zip('abc',(r1,r2,r3)): L('rhinostery','wall-t2c465'+('' if n=='c' else '-'+n),q,B)
F('rhinostery',r1+r2+r3,'built')
L('rhinostery','ledge-t8a008',[(1243,1152),(1338,1152)],B)
# deck of the two-storey house
F('grove-north',[(618,800),(654,800),(654,813),(650,838),(650,851),(651,857),(648,857),(648,869),(635,869),(635,857),(618,857)],'built')
L('grove-north','AUTOa',[(618,800),(654,800)],B); L('grove-north','AUTOc',[(651,857),(648,857)],B); L('grove-north','AUTOb',[(635,857),(620,857)],B)
# shore
q=T('t78026'); L('shore','wall-t78026',[(951,807)]+q[1:q.index((829,967))+1]+[(832,979)])
q=T('t7dcca'); L('shore','wall-t7dcca',[(1091,764)]+q[1:-1]+[(951,807)])
q=T('t7b572'); L('shore','wall-t7b572-s',[(1406,850)]+q[1:q.index((1114,771))+1]+[(1110,767)])
q=T('tb6fdf'); L('shore','wall-tb6fdf',q)
q=T('t6eb35'); L('shore','wall-t6eb35',[(1483,1176)]+q[:q.index((1088,1069))]+[(1088,1066)])
isl=[(1088,866),(1100,864),(1114,864),(1130,875),(1137,890),(1138,907),(1132,923),(1121,936),(1106,941),(1088,941),(1081,930),(1075,915),(1075,890),(1080,875)]
F('shore',isl); L('shore','wall-te961d',isl,z=True,extra=' data-unreached="1"')
cnt={}
def fix(m):
    b=m.group(1); cnt[b]=cnt.get(b,0)+1; return f'id="{b}.{cnt[b]}"'
s=open('drawing.svg').read(); head=s[:s.index('</defs>')+7]
o=head+'\n'
n=0
for a_,t in order:
    o+=f'<g id="{a_}" data-name="{t}">\n'+'\n'.join(out[a_])+'\n</g>\n'
o=re.sub(r'id="(wall-t[0-9a-f]{5})-\w+"',fix,o)
o=o.replace('AUTOa','wall-1').replace('AUTOb','wall-2').replace('AUTOc','wall-3')
open('out/drawing.svg','w').write(o+'</svg>\n')
