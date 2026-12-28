import re,random,math
src=open('decor.svg').read(); dr=open('drawing.svg').read()
def d(i): return re.search(r'id="%s"[^>]*? d="([^"]+)"'%i,dr).group(1)
pts=lambda s:re.findall(r'(-?[\d.]+),(-?[\d.]+)',s)
P=lambda l:' L'.join('%s,%s'%tuple(p) for p in l)
w23,w24,w25=(pts(d(i)) for i in('wall-23','wall-24','wall-25'))
G={}
def add(g,x): G.setdefault(g,[]).append(x)
sea=w23+[(0,1740),(0,0),(2048,0),(2048,690)]+w24[::-1]
add('coast','<path id="water.sea" data-layer="water" class="rm-f-water" d="M%s Z"/>'%P(sea))
print(w25[0],w25[-1])
add('coast','<path id="water.southeast" data-layer="water" class="rm-f-water" d="M%s Z"/>'%P(w25+[(1540,1690),(2048,1690),(2048,2048),(1230,2048)]))
add('ways','<path id="water.pond" data-layer="water" class="rm-f-pond" d="M933,937 L955,936 L953,937 L952,943 L954,949 L952,952 L936,951 L933,946 L935,939 Z"/>')
def L(g,i,dd,c='rm-f-paper rm-s-building'): add(g,f'<path id="{i}" data-layer="landmarks" class="{c}" d="{dd}"/>')
det='rm-s-decoration'
# Ahmibi Watchtower, centre 782,1137
L('ways','ahmibi.neck','M777,1134 L777,1125 L771,1125 L769,1119 L782,1121 L795,1119 L793,1125 L787,1125 L787,1134 Z')
L('ways','ahmibi.mast','M782,1121 L782,1114')
L('ways','ahmibi.beacon','M777,1109 L787,1109 L785,1114 L779,1114 Z')
L('ways','ahmibi.body','M763,1164 L768,1151 L764,1151 L764,1142 L774,1142 L775,1136 L779,1132 L785,1132 L789,1136 L790,1142 L800,1142 L800,1151 L796,1151 L801,1164 Z')
L('ways','ahmibi.balcony','M768,1151 L774,1151 L774,1142 M790,1142 L790,1151 L796,1151',det)
L('ways','ahmibi.door','M778,1164 L778,1156 L782,1152 L786,1156 L786,1164',det)
# east watchtower
g='watchtower-east'
L(g,'east-tower.body','M1244,1154 L1249,1139 L1246,1139 L1246,1129 L1255,1129 L1255,1120 L1258,1117 L1260,1121 L1264,1118 L1268,1119 L1273,1124 L1274,1129 L1282,1129 L1282,1139 L1279,1139 L1284,1154 Z')
L(g,'east-tower.balcony','M1249,1139 L1256,1139 L1256,1129 M1273,1129 L1273,1139 L1279,1139',det)
L(g,'east-tower.door','M1260,1154 L1260,1146 L1264,1142 L1268,1146 L1268,1154',det)
# Ulhaba Signal Tower
g='coast'
L(g,'ulhaba.base','M1122,878 L1124,891 L1132,898 L1144,901 L1156,898 L1164,891 L1166,878 Z')
L(g,'ulhaba.balcony','M1116,875 L1131,868 L1157,868 L1172,875 L1160,883 L1144,886 L1128,883 Z')
L(g,'ulhaba.shaft','M1131,872 L1137,832 L1151,832 L1157,872 L1144,876 Z')
L(g,'ulhaba.window','M1144,871 L1144,862',det)
L(g,'ulhaba.platform','M1129,832 L1131,824 L1157,824 L1159,832 Z')
L(g,'ulhaba.spire','M1137,824 L1144,806 L1151,824 Z')
L(g,'ulhaba.beacon','M1138,798 L1150,798 L1144,806 Z')
# thickets: boxes of the clumps on the game map
W='''655 642 699 678|718 650 812 705|615 698 690 745|760 722 818 758|667 752 748 808|873 748 958 812|980 802 1022 838|808 838 862 876|845 875 900 912|910 870 1000 930|783 903 855 950|685 982 778 1015|865 1000 899 1028|988 960 1072 1022|1086 955 1120 995|735 1035 800 1074|622 1053 683 1090|672 1093 750 1138|903 1048 992 1102|845 1098 915 1148|905 1130 1000 1182|1092 1022 1130 1090|1045 838 1108 890|1172 850 1220 905|1192 918 1262 965|1192 972 1285 1030|1250 1045 1315 1088|1310 1092 1360 1130|1325 1125 1410 1178|1378 1048 1482 1103|1433 1122 1497 1175|1148 1095 1192 1140|1062 1122 1142 1160|1132 1138 1208 1198|1232 1187 1272 1222|1122 1210 1184 1245|1193 1210 1242 1250|848 1175 905 1215|940 1175 1022 1228|717 1187 775 1217|935 1240 1000 1282|980 1292 1030 1335|1052 1250 1092 1292|1152 1062 1192 1094'''.split('|')
random.seed(52)
for n,b in enumerate(W,1):
    x0,y0,x1,y1=map(int,b.split()); q=[]
    for k in range(10):
        a=2*math.pi*k/10; r=random.uniform(.88,1.12)
        q.append((round((x0+x1)/2+(x1-x0)/2*r*math.cos(a)),round((y0+y1)/2+(y1-y0)/2*r*math.sin(a))))
    add('coast',f'<path id="thicket-{n}" data-layer="decorations" class="rm-s-wood" data-tree="tree" d="M{P(q)} Z"/>')
for g,xs in G.items():
    src,n=re.subn(r'(<g id="%s"[^>]*>\n)'%g,lambda m:m.group(1)+'\n'.join(xs)+'\n',src); assert n==1,g
open('out/decor.svg','w').write(src)
