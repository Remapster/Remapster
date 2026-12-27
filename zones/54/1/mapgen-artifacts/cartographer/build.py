import sys; sys.path.insert(0,'scratch')
from base import *
from shapely.geometry import Point,MultiPolygon
from shapely.ops import nearest_points,snap
import subprocess,math
P_=lambda s:Polygon([tuple(map(float,q.split(','))) for q in s.split()])
geoms=lambda g:list(getattr(g,'geoms',[g])) if not g.is_empty else []
F=unary_union([s for s,p in W]).buffer(.8).buffer(-.8)
# rock that stands on the shore, and rock feet of the arches: no floor
ROCK={
 'nw-peak':"724,634 731,630 740,625 752,630 764,625 778,622 788,628 790,641 785,650 772,653 758,656 744,653 731,653 725,644",
 'arch-w-n':"784,772 790,762 795,754 803,755 811,770 811,779 803,785 794,784 787,780",
 'arch-w-s':"787,828 787,807 795,801 807,797 816,806 822,818 822,830",
 'ne-rock':"913,594 911,604 905,614 905,630 911,636 920,636 925,629 926,619 934,613 945,604 950,590 930,585",
 'arch-e-s':"1175,867 1182,862 1193,867 1199,878 1197,886 1181,894 1172,889 1174,878",
 'arch-e-n':"1200,838 1201,846 1206,856 1214,860 1222,853 1231,845 1231,838 1215,815 1203,815 1198,822",
 'arch-m-s':"952,1077 960,1073 972,1077 981,1088 978,1095 966,1101 959,1106 950,1100 951,1088",
 'arch-m-n':"980,1055 981,1062 988,1068 997,1071 1005,1067 1012,1058 1004,1050 992,1035 974,1036",
 'pillar-w':"641,798 652,795 661,800 664,810 660,820 651,827 641,822 634,812 636,803",
 'pillar-m':"893,1043 902,1039 912,1041 918,1050 918,1062 911,1070 902,1074 893,1069 888,1058",
 'pillar-s':"900,1199 912,1197 923,1200 927,1212 923,1224 915,1229 902,1229 894,1220 894,1208",
 'sw-ridge':"766,1348 797,1350 806,1359 813,1364 819,1377 819,1384 806,1397 798,1384 791,1380 786,1372 780,1372 766,1378",
}
# boulders on the ground, over 9 square yalms
BOULD={'b1':"731,534 737,534 740,540 736,546 730,544 727,539",'b2':"719,847 725,846 727,851 723,855 718,853",
 'b3':"986,726 992,725 996,731 992,737 986,735 983,731",'b4':"864,1112 870,1111 874,1116 870,1122 864,1123 860,1118"}
SHIPS={'north-wreck':"915,704 927,704 935,709 981,756 985,766 983,775 976,782 967,784 957,779 910,732 904,724 903,716",
 'south-wreck':"1087,1255 1095,1256 1101,1262 1102,1270 1096,1282 1050,1328 1043,1333 1034,1334 1026,1330 1022,1322 1024,1312 1076,1260",
 'middle-wreck':"1024,1215 1072,1215 1080,1219 1086,1226 1086,1233 1080,1240 1072,1244 1027,1244 1023,1238 1024,1232 1021,1227"}
PLANK={'p1':"896,703 904,697 912,708 906,716",'p2':"965,775 973,775 973,792 965,792",'p3':"1036,1203 1044,1203 1044,1219 1036,1219",
 'p4':"1082,1207 1088,1211 1081,1225 1075,1221",'p5':"1066,1302 1081,1310 1078,1316 1062,1308",'p6':"1033,1325 1040,1325 1042,1345 1035,1346"}
ships={k:P_(v) for k,v in SHIPS.items()}; planks=unary_union([P_(v) for v in PLANK.values()])
S=unary_union(list(ships.values()))
allrock=unary_union([P_(v) for v in ROCK.values()])
F=F.difference(S.buffer(4,join_style=2)).difference(allrock)
FULL=unary_union([s for s,p in W]).buffer(.8).buffer(-.8)
COL=[Polygon(r) for g in geoms(FULL) for r in g.interiors if 34<Polygon(r).area<200]
COL=[c for c in COL if (c.centroid.y>1395 and c.centroid.x>1030) or (c.centroid.x>1060 and c.centroid.y<790)]
F=unary_union([Polygon(g.exterior,[r for r in g.interiors if Polygon(r).area>200]) for g in geoms(F)])
JUNK=[box(630,876,644.5,898),box(697.5,934,712,949),box(794,950,811,960),box(836.5,712,852,731.5),box(866,684,881,702),box(1078,939,1091,956),box(1022,788,1036,804),box(1076,824,1093,836),box(884,893,896,916),box(800,1329,831,1337)]
F=F.difference(unary_union(JUNK))
# driftwood goes: nothing narrower than 6 px but the bridges
G=F.buffer(-3).buffer(3)
keep=[g for g in geoms(F.buffer(-1.5).buffer(1.5).difference(G.buffer(.3))) ]
BR=[box(808,700,848,745),box(798,936,850,975),box(866,995,925,1022),box(878,798,925,826),box(936,1222,968,1250),box(1012,1165,1050,1185),box(804,1312,850,1334)]
G=unary_union([G]+[F.buffer(-1.3).buffer(1.3).intersection(b) for b in BR])
G=unary_union([G.difference(box(820,1332,850,1345)),planks])
# doors: the way narrows to the door
for cut,door in ((box(1174,1086,1194,1096),box(1180,1085,1188,1093)),(box(1214,984,1226,1002),box(1212,988,1217.5,996)),(box(1238,1205,1258,1218),box(1244,1215,1252,1219))):
    G=unary_union([G.difference(cut),door])
G=G.difference(unary_union([box(1222,660,1229,667.5),box(1222,676.5,1229,684)]))
G=G.difference(allrock.difference(planks))
G=unary_union([g for g in geoms(G) if g.area>700])
# holes under 9 square yalms are floor
G=unary_union([Polygon(g.exterior,[r for r in g.interiors if Polygon(r).area>75]) for g in geoms(G)])
G=G.difference(unary_union([c.simplify(1) for c in COL]))
G=G.difference(unary_union([P_(v) for v in BOULD.values()]))
def tidy(g,t=.9):
    g=g.simplify(t); 
    r=lambda ring:[(round(x),round(y)) for x,y in ring.coords]
    out=[]
    for q in geoms(g):
        out.append(Polygon(r(q.exterior),[r(i) for i in q.interiors if Polygon(i).area>20]).buffer(0))
    return unary_union(out)
G=tidy(G); print('main parts',[(round(g.area),[round(b) for b in g.bounds]) for g in geoms(G)])
G=unary_union([max(geoms(g.buffer(0)),key=lambda q:q.area) for g in geoms(G)])
# exits: floor past the zone lines goes to context
XS=box(1030,1475,1200,1530); XE=box(1283,785,1345,850)
ctx=[G.intersection(XS).intersection(box(1030,1470,1142,1530)),G.intersection(XE).intersection(box(1283,785,1326,850))]
G=G.difference(XS).difference(XE).difference(box(780,1300,814,1345))
CTX={'to-54-10-west':"657,948 653,943 611,917 608,954 643,970 654,961 664,960 660,953",
 'to-54-10-bridge':"814,1319 814,1329 808,1332 798,1327 791,1336 785,1339 777,1336 774,1329 775,1318 783,1310 775,1300 775,1288 785,1285 796,1283 803,1285 812,1292 813,1286 825,1287 826,1304 824,1312 815,1316",
 'to-54-10-south':"768,1432 755,1435 752,1446 745,1444 730,1440 730,1472 748,1464 768,1455",
 'd-1ig':"1180,1093 1188,1093 1188,1126 1180,1126",'d-1ih':"1217,988 1250,988 1250,996 1217,996",'d-1ie':"1244,1215 1244,1182 1252,1182 1252,1215",
 'd-plateau':"1151,1177 1184,1177 1184,1190 1151,1190"}
OPEN=[box(656.5,947.5,664.5,960.5),box(813,1318,815,1331),box(765,1430,769,1457),box(1179,1092,1189,1094),box(1216,987,1219,997),box(1243,1214,1253,1216.5),
 box(1149,1178,1153,1189),box(1086,405,1091,433),box(1100,1474,1140,1476),box(1282,785,1284,850)]

LEDGE={ # drops inside the floor: (points, area)
 'plateau-n':"1082,1172 1098,1173 1106,1171 1111,1164 1121,1162 1128,1159 1140,1157",
 'plateau-s':"1090,1200 1091,1193 1104,1192 1115,1194 1117,1206 1122,1213 1139,1212",
 'spur-w':"1079,1177 1076,1186 1076,1198 1078,1212",
 'knob':"1020,1182 1031,1181 1034,1186 1034,1197",
 'south-w':"1027,1396 1028,1380 1032,1372 1044,1370 1040,1360",
 'south-e':"1068,1340 1067,1358 1077,1368 1079,1381 1083,1396",
 'hillock':"1108,1312 1104,1321 1098,1324 1090,1319",
 'wreck-foot':"897,687 901,691 906,702",
 'arc-step':"1024,737 1036,737 1050,738 1057,744 1065,743",
 'mound':"955,798 960,803 971,803",
 'west-terrace-e':"673,934 687,936 691,942 689,956",
 'room-1ih':"1189,966 1191,985 1184,992 1185,998 1198,998 1197,987",
 'room-1ig':"1159,1060 1181,1062 1180,1069 1191,1069 1190,1057",
 'room-1ie':"1223,1242 1242,1240 1241,1233 1254,1232 1254,1246",
}
def area(p):
    x,y=p
    if y>1395 and x>1020: return 'south-cave'
    if x<835 and y<728: return 'north-west-islet'
    if x>895 and y<603 and x<1092 and (y<575 or x<935): return 'north-east-strip'
    if x<906 and y<975: return 'west-shore'
    if (x>1070 and y<790 and (x>1100 or y>660)): return 'east-caves'
    if x<930 and y>1190: return 'south-west'
    if y>1150: return 'south-shore'
    if x>1040 and y>778 and y<945: return 'east-shore'
    if y<830: return 'north-shore'
    return 'middle-shore'
NAMES={'south-cave':'South cave','north-west-islet':'North-west islet','north-east-strip':'North-east strip','west-shore':'West shore','east-caves':'East caves','south-west':'South-west shore','south-shore':'South shore','east-shore':'East shore','north-shore':'North shore','middle-shore':'Middle shore','wrecks':'Wrecks','rocks':'Rocks in the water','floor':'Floor','ways-on':'Ways on'}
def build():
    deck=ships['middle-wreck']
    U=unary_union([G,ships['north-wreck'],ships['south-wreck']])
    A=unary_union([U,deck])
    op=unary_union(OPEN); traces=[(i,l) for i,(tr,l,h,k) in T.items() if tr=='reef' and l.length>25]
    E={k:[] for k in NAMES}; used={}
    n=[0]
    def lineout(pts,ar,built=False,extra='',tid=None,kind='wall',closed=False,layer='walls'):
        if tid is None or tid in used: n[0]+=1; tid=f'{kind}-{n[0]}'
        used[tid]=1
        d='M'+' L'.join(f'{int(round(x))},{int(round(y))}' for x,y in pts)+(' Z' if closed else '')
        E[ar].append(f'<path id="{tid}" class="rm-s-wall{"_built" if built else ""}" data-layer="{layer}"{extra} d="{d}"/>')
    sb=S.buffer(1.2)
    runs=[]
    for g in geoms(A):
        un=g.area<3000 or (g.bounds[1]<500 and g.area<20000)
        if g.bounds[1]>1300 and g.bounds[0]<800 and g.area<3000: un=False
        for ring in [g.exterior,*g.interiors]:
            pts=[tuple(p) for p in ring.coords]
            lab=[]
            for a,b in zip(pts,pts[1:]):
                m=((a[0]+b[0])/2,(a[1]+b[1])/2); s=LineString([a,b])
                if s.length and s.intersection(op).length>.6*s.length: lab.append(None); continue
                bt=s.intersection(sb).length>.8*s.length
                mp=Point(m); best=min(traces,key=lambda t:t[1].distance(mp)); 
                lab.append((bt,'wrecks' if bt else ('rocks' if False else area(m)),best[0] if best[1].distance(mp)<4 and not bt else ''))
            N=len(lab)
            if all(l is None for l in lab): continue
            # absorb short trace runs: one pass with a majority over the stretch of one area
            grp=[]; 
            st=next((i for i in range(N) if lab[i] is None or lab[i][:2]!=lab[i-1][:2] if lab[i-1] is not None),next((i for i in range(N) if lab[i-1] is None and lab[i] is not None),0))
            order=[(st+i)%N for i in range(N)]
            for i in order:
                k=None if lab[i] is None else lab[i][:2]
                if grp and grp[-1][0]==k: grp[-1][1].append(i)
                else: grp.append((k,[i]))
            for k,ix in grp:
                if k is None: continue
                # cut the stretch where the traced line changes for good (over 60 px)
                seg=[]; 
                for i in ix:
                    L=LineString([pts[i],pts[i+1]]).length; t=lab[i][2]
                    if seg and seg[-1][0]==t: seg[-1][1]+=L; seg[-1][2].append(i)
                    else: seg.append([t,L,[i]])
                m=[]
                for sg in seg:
                    if m and (sg[1]<60 or sg[0]=='' or sg[0]==m[-1][0]): m[-1][1]+=sg[1]; m[-1][2]+=sg[2]
                    elif m and (m[-1][1]<60 or m[-1][0]==''): m[-1]=[sg[0],m[-1][1]+sg[1],m[-1][2]+sg[2]]
                    else: m.append(sg)
                whole=len(grp)==1
                for sg in m:
                    q=[pts[sg[2][0]]]+[pts[i+1] for i in sg[2]]
                    runs.append((sg[1],q,k,sg[0] or None,un,whole and len(m)==1))
    for L,q,k,t,un,cl in sorted(runs,key=lambda r:-r[0]):
        lineout(q[:-1] if cl else q,k[1],k[0],' data-unreached="1"' if un else '',t,closed=cl)
    # ledges, their free ends pulled on to the wall they join
    edge=unary_union([LineString(r.coords) for g in geoms(A) for r in [g.exterior,*g.interiors]])
    vs=[c for g in geoms(A) for r in [g.exterior,*g.interiors] for c in r.coords]
    for nme,s in LEDGE.items():
        q=[tuple(map(float,p.split(','))) for p in s.split()]
        for i in (0,-1):
            p=Point(q[i]); d_=edge.distance(p)
            if d_<(4 if nme=='wreck-foot' and i==0 else 9):
                v=min(vs,key=lambda c:math.hypot(c[0]-p.x,c[1]-p.y))
                if math.hypot(v[0]-p.x,v[1]-p.y)<7: q[i]=v
                else: q[i]=nearest_points(edge,p)[0].coords[0]
            print(nme,'start' if i==0 else 'end',round(d_,1),q[i])
        lineout(q,area(q[len(q)//2]),False,'',kind='ledge')
    # rocks: closed outlines, no floor
    for nme,s in ROCKW.items(): lineout(list(P_(s).exterior.coords)[:-1],'rocks',False,'',closed=True)
    # hold of the middle wreck
    lineout([(1043,1215),(1043,1244)],'wrecks',True,'',layer='walls-hidden')
    def fl(g,ar,lay,cls,extra=''):
        n[0]+=1
        d=' '.join('M'+' L'.join(f'{int(round(x))},{int(round(y))}' for x,y in list(r.coords)[:-1])+' Z' for q in geoms(g) for r in [q.exterior,*q.interiors])
        E[ar].insert(0,f'<path id="floor-{n[0]}" class="rm-f-{cls}" data-layer="{lay}" fill-rule="evenodd"{extra} d="{d}"/>')
    for g in geoms(G): fl(g,'floor','floor-L0','floor_field')
    fl(ships['north-wreck'],'wrecks','floor-L0','floor_built'); fl(ships['south-wreck'],'wrecks','floor-L0','floor_built')
    fl(P_("1024,1215 1043,1215 1043,1244 1027,1244 1023,1238 1024,1232 1021,1227"),'wrecks','floor-L0','floor_built')
    fl(deck,'wrecks','floor-L1','floor_built')
    for g in ctx:
        g=max(geoms(g),key=lambda q:q.area); fl(g,'ways-on','context','floor_field')
    for k,v in CTX.items():
        g=max(geoms(P_(v).difference(A)),key=lambda q:q.area); fl(g,'ways-on','context','floor_built' if k=='to-54-10-west' else 'floor_field',' data-covered="yes"' if k[:2]=='d-' else ' data-covered="no"')
    src=open('out/drawing.svg').read(); head=src[:src.index('</defs>')+7]
    open('out/drawing.svg','w').write(head+'\n'+''.join(f'<g id="{k}" data-name="{NAMES[k]}">\n'+'\n'.join(E[k])+'\n</g>\n' for k in ['floor','ways-on']+[x for x in NAMES if x not in('floor','ways-on')] if E[k])+'</svg>\n')
ROCKW={'pillar-1':"783,747 784,751 791,754 800,751 803,744 797,735 790,732 784,736 782,742",
 'pillar-2':"753,1021 768,1022 775,1015 778,1009 770,1004 767,999 762,998 750,1005 749,1015",
 'pillar-3':"772,997 779,1000 788,997 791,990 783,980 774,979 769,988",
 'pillar-4':"873,612 879,618 886,618 896,610 897,605 891,594 882,592 875,597 871,603",
 'pillar-5':"929,1108 934,1103 942,1103 949,1110 948,1118 939,1124 931,1121",
 'pillar-6':"929,1131 932,1126 938,1126 941,1132 938,1137 932,1137"}
ROCKW.update({k:v for k,v in ROCK.items() if k in('pillar-w','pillar-m','pillar-s','arch-w-n','arch-e-s','arch-m-s')})
if __name__=='__main__': build()
