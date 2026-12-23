import re
p='out/decor.svg'; s=open(p).read()
G={}
def a(g,x): G.setdefault(g,[]).append(x)
from shapely.geometry import Polygon
def inset(d,by=1.6):
    pts=[tuple(map(float,q.split(','))) for q in re.findall(r'[\d.]+,[\d.]+',d)]
    q=Polygon(pts).buffer(-by,join_style=2)
    return 'M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in list(q.exterior.coords)[:-1])+' Z'
SOLID={'oval-tower','depot-north','depot-south','ore-heap-north','auction-block','stable-tower'}
def f(g,i,d,c='rm-f-building',x=''):
    if i in SOLID: c='rm-s-building rm-f-building'
    else: d=inset(d)
    a(g,f'<path id="{i}" data-layer="landmarks" class="{c}"{x} d="{d}"/>')
def l(g,i,d,c='rm-s-building',lay='landmarks'): a(g,f'<path id="{i}" data-layer="{lay}" class="{c}" d="{d}"/>')
B='rm-f-building rm-s-building'
# oval tower and overhead trestle
f('north-gate','oval-tower','M794,714 L795,682 L800,673 L806,669 L815,666 L837,666 L846,669 L852,674 L857,684 L857,748 L851,758 L843,765 L809,765 L800,758 L794,748 Z')
l('north-gate','trestle','M810,765 V874 M842,765 V874','rm-s-decoration','decorations')
l('north-gate','trestle-arch','M812,793 H841 M812,868 H841','rm-s-trail','decorations')
# depot
f('depot','depot-north','M755,1011 L755,909 L758,896 L768,886 L781,883 L842,883 L842,906 L868,906 L879,911 L884,921 L884,1011 Z')
f('depot','depot-south','M755,1037 L884,1037 L884,1126 L862,1126 L862,1129 L781,1129 L781,1107 L755,1107 Z')
a('depot','<rect id="depot-apse-fill" data-layer="landmarks" class="rm-f-building" x="787" y="1129" width="78" height="21" rx="8"/>')
a('depot','<rect id="depot-apse" data-layer="landmarks" class="rm-s-building" x="787" y="1129" width="78" height="21" rx="8"/>')
l('depot','depot-corner','M884,1114 V1126 H862 L854,1118 V1101 H884')
# ore heaps
f('miners-yard','ore-heap-large','M564,973 L614,973 L614,933 L632,915 L647,915 L648,927 L666,946 L666,1010 L646,1031 L646,1038 L588,1038 L580,1030 L573,1017 L575,1003 L570,990 Z')
f('miners-yard','ore-heap-south','M588,1038 L646,1038 L646,1097 L641,1097 L628,1082 L602,1077 L593,1062 L594,1048 Z')
f('miners-yard','ore-heap-north','M694,794 L737,794 L737,819 L722,835 L694,835 Z')
# auction house
f('auction-house','auction-block','M1011,941 L1165,941 L1165,1005 L1152,1005 L1152,966 L1126,966 L1126,979 L1050,979 L1050,966 L1024,966 L1024,1005 L1011,1005 Z')
l('auction-house','auction-roof','M1048,921 L1024,1009 M1130,920 L1147,1009 M994,1005 L1006,1009 L1024,1009 L1038,1018 L1058,1025 L1112,1025 L1133,1018 L1147,1009 L1168,1009 L1181,1004','rm-s-decoration')
# gate towers
for n,x in(('west',1004),('east',1070)):
    a('south-gate',f'<ellipse id="gate-tower-{n}-fill" data-layer="landmarks" class="rm-f-building" cx="{x}" cy="1250" rx="12" ry="15"/>')
    a('south-gate',f'<ellipse id="gate-tower-{n}" data-layer="landmarks" class="rm-s-building" cx="{x}" cy="1250" rx="12" ry="15"/>')
# stables
f('stables-yard','stable','M1165,1229 L1166,1190 L1172,1172 L1183,1158 L1198,1151 L1223,1150 L1247,1156 L1256,1165 L1266,1190 L1267,1229 L1267,1267 L1242,1267 L1242,1242 L1178,1242 Z')
l('stables-yard','stable-edge','M1209,1150 L1198,1151 L1183,1158 L1172,1172 L1166,1190 L1165,1229 L1178,1242 L1242,1242 L1242,1267 L1267,1267 L1267,1229 L1266,1190 L1256,1165 L1247,1156 L1223,1150')
f('stables-yard','stable-tower','M1270,1147 L1283,1153 L1288,1165 L1283,1177 L1270,1183 L1257,1177 L1251,1165 L1257,1153 Z')
# ore street
l('ore-street','row-north-edge','M1446,704 H1478')
f('ore-street','row-north','M976,634 L1152,634 L1186,690 L1232,693 L1238,704 L1478,704 L1478,774 L1400,774 L1389,785 L1389,794 L1214,794 L1214,742 L1179,742 L1179,794 L1139,794 L1131,790 L1126,781 L1126,742 L1119,726 L1105,711 L1103,700 L976,700 Z')
f('ore-street','row-west','M976,770 L1041,770 L1053,777 L1060,787 L1062,794 L1062,893 L976,893 Z')
l('ore-street','row-west-edge','M976,770 V893 H1062')
f('ore-street','cellar-block','M1126,858 L1157,858 L1162,861 L1165,866 L1165,882 L1196,882 L1196,893 L1126,893 Z')
l('ore-street','cellar-block-edge','M1126,893 H1196')
f('ore-street','row-middle','M1191,882 L1191,878 L1194,873 L1199,871 L1229,871 L1229,886 L1267,886 L1273,889 L1273,974 L1267,980 L1229,980 L1222,973 L1222,954 L1203,954 L1196,947 L1196,893 L1191,893 Z')
l('ore-street','row-middle-edge','M1273,921 V974 L1267,980 H1235')
f('ore-street','row-south','M1273,921 L1280,921 L1280,947 L1370,947 L1370,921 L1338,921 L1333,918 L1331,913 L1331,866 L1333,861 L1338,858 L1389,858 L1389,900 L1400,912 L1478,912 L1478,990 L1355,990 L1355,1031 L1254,1031 L1240,1025 L1235,1011 L1235,980 L1267,980 L1273,974 Z')
f('ore-street','guild','M1506,774 L1400,774 L1389,785 L1389,900 L1400,912 L1506,912 Z')
l('ore-street','guild-edge','M1389,794 V785 L1400,774 H1506 V912 H1400 L1389,900 V850')
for n,y in(('north',718.5),('south',749)):
    a('ore-street',f'<circle id="ramp-post-{n}" data-layer="landmarks" class="rm-s-building" cx="971" cy="{y}" r="5"/>')
l('mog-court','mog-outer-wall','M1355,1031 V990 H1478 M1355,1101 V1134 H1392')
l('cliffs','cliff-post','M684,640 H703','rm-s-decoration')
for g,xs in G.items():
    s=re.sub(r'(<g id="%s"[^>]*>\n).*?(</g>)'%g,lambda m:m[1]+'\n'.join(xs)+'\n'+m[2],s,flags=re.S)
open(p,'w').write(s)
