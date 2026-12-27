import json,re
from shapely.geometry import shape,Polygon,LineString,box
from shapely.ops import unary_union
def P(s): return [tuple(map(int,p.split(','))) for p in s.split()]
def mx(p): return [(1536-x,y) for x,y in p]
def my(p): return [(x,2240-y) for x,y in p]
W=[] # area, kind, layer, pts, closed
def w(area,s,kind='wall',layer='walls',closed=False):
    W.append((area,kind,layer,P(s) if isinstance(s,str) else s,closed))
# --- outer walls, clockwise; consecutive chains share end points
ext=[
('north-way','730,648 730,602 800,602 806,608 806,666 870,666 870,730 911,730'),
('north-canal','911,730 916,725 998,725 1003,730 1003,842 1010,853'),
('canal-ring','1010,853 1050,853 1056,850 1056,843 1075,843 1075,850 1081,853 1101,853 1107,850 1133,850 1139,853 1166,853 1173,843'),
('canal-ring','1173,843 1173,774 1178,770 1190,770 1195,774 1195,788 1198,794 1198,819 1195,826 1195,843 1202,853'),
('canal-ring','1202,853 1254,853 1259,858 1259,906 1264,917'),
('east-canal','1264,917 1325,917 1330,923 1344,923'),
None,
('east-canal','1344,933 1330,933 1325,939 1318,939 1318,973 1331,986 1331,998 1318,1011 1306,1011 1293,998 1293,986 1306,973 1306,939 1264,939'),
('canal-ring','1264,939 1259,950 1259,998 1254,1003 1202,1003 1195,1014'),
('south-canal','1195,1014 1195,1099 1202,1109 1225,1109 1225,1101 1231,1094 1234,1094 1240,1086 1256,1086 1262,1094 1265,1094 1271,1101 1271,1115 1280,1115'),
None,
('south-canal','1280,1125 1271,1125 1271,1131 1254,1131 1254,1152'),
None,
('south-canal','1242,1152 1242,1131 1203,1131 1197,1134 1171,1134 1165,1131 1149,1131 1142,1134 1142,1141 1123,1141 1123,1134 1117,1131 1107,1131 1102,1126 1062,1126 1062,1173'),
('west-canal','1062,1173 1082,1173 1086,1179 1088,1179'),
None,
('west-canal','1088,1189 1086,1189 1082,1195 1079,1195 1079,1203 1064,1218 1048,1218 1033,1203 1033,1195 986,1195 981,1190 981,1131 947,1131 941,1134 915,1134 909,1131 870,1131'),
('great-hall','870,1131 870,1190 798,1190 791,1184 781,1194 755,1194 726,1165 726,1131 717,1131 712,1126 712,1125'),
('west-chamber','712,1125 696,1125 696,1123 691,1123 691,1126 678,1139 666,1139 653,1126 653,1114 666,1101 678,1101 691,1114 691,1117 696,1117 696,1115 712,1115'),
('great-hall','712,1115 712,1114 717,1109 726,1109 726,1075 736,1066 730,1058 730,1018'),
('fountain-way','730,1018 730,992 732,988 736,986 781,986 794,973 806,973 819,986 858,986 858,951'),
None,
('fountain-way','870,951 870,998 819,998 806,1011 794,1011 781,998 742,998 742,1018'),
('great-hall','742,1018 742,1054 746,1056 755,1046 781,1046 810,1075 810,1109 819,1109 824,1114 824,1115 848,1115'),
('west-canal','848,1115 848,1112 851,1109 910,1109 917,1099 917,1030 922,1026'),
('bed-tunnels','922,1026 922,1004 926,991 939,987 987,987 987,958'),
('north-canal','987,958 981,953 981,938 978,934 978,908 981,902 981,883 978,877 978,851 981,845 981,747 957,747 950,750 950,757 931,757 931,750 925,747 916,747 911,742'),
('north-way','911,742 858,742 858,678 779,678'),
None,
('north-way','779,666 794,666 794,614 742,614 742,648')]
ring=[]
for e in ext:
    if e: ring+= [p for p in P(e[1]) if not ring or p!=ring[-1]]; w(*e)
isl=[
('canal-ring','997,958 1003,953 1003,885 1010,875 1102,875 1109,886 1109,987 997,987'),
('canal-ring','1131,886 1138,875 1165,875 1171,878 1197,878 1203,875 1237,875 1237,909 1234,915 1234,941 1237,947 1237,981 1203,981 1197,978 1171,978 1165,981 1131,981'),
('bed-tunnels','1109,997 1061,997 1061,1032 1059,1032 1059,1037 1062,1037 1075,1050 1075,1062 1062,1075 1050,1075 1037,1062 1037,1050 1050,1037 1053,1037 1053,1032 1051,1032 1051,997 941,997 935,999 933,1005 933,1026 939,1030 939,1045 942,1050 942,1075 939,1082 939,1099 946,1109 998,1109 1003,1114 1003,1173 1050,1173 1050,1114 1102,1114 1107,1109 1166,1109 1173,1099 1173,1014 1166,1003 1114,1003 1109,998'),
('great-hall','810,1165 810,1131 819,1131 824,1126 824,1125 848,1125 848,1128 851,1131 858,1131 858,1178 803,1178 800,1173'),
('bed-tunnels','1053,1050 1058,1050 1062,1054 1062,1058 1058,1062 1053,1062 1049,1058 1049,1054'),
('west-chamber','669,1114 674,1114 678,1118 678,1122 674,1126 669,1126 665,1122 665,1118')]
for a,s in isl: w(a,s,closed=True)
floor=Polygon(ring,[P(s) for _,s in isl]); assert floor.is_valid
from shapely.geometry.polygon import orient
OF=orient(floor)
# --- canal edges (ledges)
L=lambda a,s:w(a,s,'ledge')
L('north-canal','987,797 987,741 951,741 949,743 933,743 931,741 919,741 919,731 997,731 997,797')
L('north-canal','925,731 925,741')
L('north-canal','997,803 997,842 1002,851 1002,859 1098,859 1108,864 1132,864 1142,859 1161,859 1171,854 1179,854 1179,778 1189,778 1189,793 1191,797 1191,819')
L('north-canal','987,803 987,841 992,852 992,876 987,888 987,901 990,902 990,921')
L('north-canal','985,908 985,931 987,935 987,950 997,950 997,887 1002,877 1002,869 1098,869 1108,874 1115,874 1115,925')
L('canal-ring','1186,807 1186,826 1189,827 1189,854 1197,854 1207,859 1253,859 1253,906 1258,916 1258,923 1321,923 1321,933 1258,933 1258,941 1253,951 1253,997 1207,997 1197,1002 1189,1002 1189,1053')
L('canal-ring','1125,925 1125,874 1132,874 1142,869 1161,869 1171,864 1197,864 1207,869 1243,869 1243,902 1248,914 1248,942 1243,954 1243,987 1207,987 1197,992 1171,992 1161,987 1125,987 1125,931')
L('canal-ring','1115,931 1115,997 1161,997 1171,1002 1179,1002 1179,1053')
L('south-canal','1189,1059 1189,1110 1197,1110 1207,1115 1234,1115 1234,1102 1243,1102 1243,1112')
L('south-canal','1253,1112 1253,1102 1262,1102 1262,1115 1271,1115')
L('south-canal','1271,1125 1207,1125 1197,1120 1171,1120 1161,1125 1143,1125 1141,1127 1125,1127 1123,1125 1111,1125 1111,1115 1161,1115 1171,1110 1179,1110 1179,1059')
L('south-canal','1117,1115 1117,1125')
L('west-canal','935,1075 935,1053 933,1049 933,1034 923,1034 923,1110 915,1110 905,1115 855,1115 855,1125 905,1125 915,1120 941,1120 951,1125 987,1125 987,1189 1042,1189 1042,1202 1051,1202 1051,1192')
L('west-canal','1061,1192 1061,1202 1070,1202 1070,1189 1079,1189 1079,1179 997,1179 997,1115 951,1115 941,1110 933,1110 933,1082 930,1081 930,1063')
# gated walls across the three alcoves
for a,x,y0,y1,g0,g1 in [('north-canal',941,743,757,747,753),('canal-ring',1066,843,859,847,853),('south-canal',1133,1127,1141,1131,1137)]:
    w(a,[(x,y0),(x,g0)]); w(a,[(x,g1),(x,y1)])
# the crossing past z4p0 (upper) and z4p6 (lower)
CROSS=[('floor-L0','730,666 779,666 779,678 730,678'),('floor-L1','730,648 742,648 742,678 730,678')]
w('north-way','779,666 742,666'); w('north-way','779,678 742,678')
w('north-way','730,648 730,666'); w('north-way','742,648 742,666'); w('north-way','742,666 742,678'); w('north-way','742,678 730,678')
w('north-way','742,666 730,666 730,678','wall','walls-hidden')
# one-way drop past z4p6
L('north-way','779,666 779,678')
# --- bars over the bed: polygon, edges, hidden walls below
L1=[]
def bar(a,b,edges,hid):
    L1.append((a,box(*b)))
    for e in edges: w(a,e,'ledge')
    for h in hid: w(a,h,'ledge','walls-hidden')
bar('north-canal',(987,797,997,803),['987,797 997,797','987,803 997,803'],['987,797 987,803','997,797 997,803'])
bar('canal-ring',(1115,925,1125,931),['1115,925 1125,925','1115,931 1125,931'],['1115,925 1115,931','1125,925 1125,931'])
bar('south-canal',(1179,1053,1189,1059),['1179,1053 1189,1053','1179,1059 1189,1059'],['1179,1053 1179,1059','1189,1053 1189,1059'])
bar('north-canal',(987,950,997,958),['987,958 997,958'],['987,950 987,958','997,950 997,958'])
bar('west-canal',(923,1026,933,1034),['922,1026 933,1026'],['923,1026 923,1034','933,1026 933,1034'])
bar('canal-ring',(1109,987,1115,997),['1109,987 1109,997'],['1109,987 1115,987','1109,997 1115,997'])
bar('west-canal',(848,1115,855,1125),['848,1115 848,1125'],['848,1115 855,1115','848,1125 855,1125'])
bar('west-canal',(1079,1179,1086,1189),['1086,1179 1086,1189'],['1079,1179 1086,1179','1079,1189 1086,1189'])
bar('east-canal',(1321,923,1330,933),['1330,923 1330,933'],['1321,923 1330,923','1321,933 1330,933'])
bar('great-hall',(712,1115,726,1125),['712,1115 712,1125'],['712,1115 726,1115','712,1125 726,1125'])
bar('great-hall',(810,1115,824,1125),['824,1115 824,1125'],['810,1115 824,1115','810,1125 824,1125'])
bar('great-hall',(765,1113,771,1127),[],['765,1113 771,1113','765,1127 771,1127'])
for x in (747,782):
    for y in (1085,1149): bar('great-hall',(x,y,x+7,y+6),[],[[(x,y),(x,y+6)],[(x+7,y),(x+7,y+6)]])
# --- hall: one quarter / half, mirrored
for t in ('759,1068 765,1068 765,1053 758,1053 733,1078 733,1085 747,1085','754,1085 765,1085 765,1076 759,1076','747,1085 754,1085'):
    for r in (P(t),mx(P(t)),my(P(t)),mx(my(P(t)))): w('great-hall',r,'ledge')
for t in ('747,1091 733,1091 733,1113 731,1115 726,1115','765,1113 765,1091 754,1091','747,1091 754,1091'):
    for r in (P(t),mx(P(t)),my(P(t)),mx(my(P(t)))): w('great-hall',r,'ledge')
for t in ('726,1115 726,1125','765,1113 765,1127'): 
    for r in (P(t),mx(P(t))): w('great-hall',r,'ledge')
for p in (P('733,1113 765,1113'),): 
    for r in (p,mx(p),my(p),mx(my(p))): w('great-hall',r,'ledge')
ctx=[('north-way','730,678 742,678 742,712 730,712'),
('north-way','730,666 730,678 698,678 698,666'),
('fountain-way','858,951 858,934 832,934 832,922 870,922 870,951'),
('west-canal','1088,1179 1120,1179 1120,1189 1088,1189'),('south-canal','1242,1152 1254,1152 1254,1184 1242,1184'),
('south-canal','1280,1115 1312,1115 1312,1125 1280,1125'),('east-canal','1344,923 1376,923 1376,933 1344,933')]
# --- traced ids: the traced line each of mine runs along most
tr={}
for m_ in re.finditer(r'id="wall-(t\w+)"[^>]*? d="([^"]+)"',open('walls.svg').read()):
    pts=[tuple(map(float,a.split(','))) for a in re.findall(r'[\d.]+,[\d.]+',m_[2])]
    tr[m_[1]]=LineString(pts)
c=[]
for i,(a,k,l,p,cl) in enumerate(W):
    if l!='walls': continue
    b=LineString(p+[p[0]] if cl else p).buffer(2.6)
    c+=[(b.intersection(t).length,i,n) for n,t in tr.items() if b.intersection(t).length>.5*min(t.length,LineString(p).length)]
ids={};used=set()
for s,i,n in sorted(c,reverse=True):
    if i not in ids and n not in used: ids[i]=n; used.add(n)
names={'north-way':'North Way','north-canal':'North Canal','canal-ring':'Canal Ring','east-canal':'East Canal','south-canal':'South Canal','west-canal':'West Canal','great-hall':'Great Hall','west-chamber':'West Chamber','fountain-way':'Way to Full Moon Fountain','bed-tunnels':'Bed Tunnels'}
G={a:[] for a in names}
d=lambda p,z:'M'+' L'.join(f'{int(x)},{int(y)}' for x,y in p)+('Z' if z else '')
n=0
def fl(a,layer,dd,cls='rm-f-floor_built'):
    global n;n+=1;G[a].append(f'<path id="floor-{n}" class="{cls}" data-layer="{layer}" d="{dd}"/>')
fl('canal-ring','floor-L0',d(list(OF.exterior.coords)[:-1],1)+' '+' '.join(d(list(h.coords)[:-1],1) for h in OF.interiors))
for a,b in L1: fl(a,'floor-L1',d(list(b.exterior.coords)[:-1],1))
for a,s in ctx:
    fl(a,'context',d(P(s),1))
    if a in('north-way','fountain-way'): G[a][-1]=G[a][-1].replace(' d=',' data-covered="no" d=')
for l,q_ in CROSS: fl('north-way',l,d(P(q_),1))
j=0
for i,(a,k,l,p,cl) in enumerate(W):
    if i in ids: t=f'{k}-{ids[i]}'
    else: j+=1;t=f'{k}-{j}'
    z=cl or p[0]==p[-1]
    if p[0]==p[-1]: p=p[:-1]
    G[a].append(f'<path id="{t}" class="rm-s-wall_built" data-layer="{l}" d="{d(p,z)}"/>')
src=open('drawing.svg').read(); head=src[:src.index('</defs>')+7]
open('out/drawing.svg','w').write(head+'\n'+'\n'.join(f'<g id="{a}" data-name="{names[a]}">\n'+'\n'.join(x)+'\n</g>' for a,x in G.items())+'\n</svg>\n')
# shapes that did not change keep the id they had
import collections
rx=re.compile(r'<path id="([^"]+)"([^>]*?) data-layer="([^"]+)"([^>]*?) d="([^"]+)"/>')
old={(m[3],m[5]):m[1] for m in rx.finditer(open('scratch/r0.svg').read())}
new=open('out/drawing.svg').read(); keys=[(m[1],(m[3],m[5])) for m in rx.finditer(new)]
hand={'M779,666 L779,678':'ledge-9','M730,678 L742,678 L742,712 L730,712Z':'floor-18','M730,666 L730,678 L698,678 L698,666Z':'floor-19'}
taken=set(old.values()); mp={}; cnt=100
for i_,k_ in keys:
    if k_ in old: mp[i_]=old[k_]
    elif k_[1] in hand: mp[i_]=hand[k_[1]]
    elif i_ in taken:
        cnt+=1; mp[i_]=re.sub(r'-.*','',i_)+f'-{cnt}'
    else: mp[i_]=i_
assert len(set(mp.values()))==len(keys)
new=re.sub(r'<path id="([^"]+)"',lambda m:f'<path id="{mp[m[1]]}"',new); open('out/drawing.svg','w').write(new)
g=json.load(open('walkable.geojson'))
u=unary_union([shape(f['geometry']).buffer(0) for f in g['features']])
print('ids',len(ids),'of',len(W))
for nm,r in (('walkable not drawn',u.difference(floor)),('drawn not walkable',floor.difference(u))):
    print(nm,round(r.area))
    for q_ in sorted(getattr(r.buffer(-1).buffer(1),'geoms',[r]),key=lambda s:-s.area)[:12]: print('  ',round(q_.area),[round(v) for v in q_.bounds])
