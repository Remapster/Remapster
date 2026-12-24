import re
R='./'
river=open(R+'scratch/river.d').read()
P='M1249,1042 L1258,1038 L1267,1034 L1267,1015 L1273,1005 L1284,1000 L1292,991 L1305,1008 L1309,1012 L1316,1014 L1324,1012 L1328,994 L1320,984 L1311,975 L1301,972 L1287,972 L1281,968 L1268,973 L1249,970 L1241,975 L1232,983 L1229,988 L1229,1019 L1230,1027 L1237,1035 Z'
B='rm-f-building rm-s-building'
pit=lambda i,d,c=B,l='landmarks':f'<path id="{i}" data-layer="{l}" class="{c}" d="{d}"/>'
g={
'river':[f'<path id="water.river" data-layer="water" class="rm-f-water" fill-rule="evenodd" d="{river}"/>'],
'north-west':[pit('pit.west','M592,986 L599,992 L623,1003 L625,1008 L613,1011 L607,1015 L599,1015 L593,1010 L591,1000 Z')],
'south-west':[pit('pit.south','M973,1236 L980,1230 L987,1230 L992,1225 L1001,1225 L1008,1231 L1010,1240 L1007,1248 L1003,1249 L991,1243 L976,1238 Z')],
'south-east':[pit('pit.east','M1580,1101 L1587,1109 L1592,1120 L1591,1130 L1586,1137 L1576,1138 L1561,1136 L1567,1130 L1574,1118 Z')],
'north-river':[pit('pit.north','M1132,717 L1138,727 L1144,737 L1143,748 L1138,753 L1126,753 L1114,752 L1119,746 L1125,734 Z','rm-s-decoration','decorations')],
'abbey':[pit('abbey.building','M1027,1051 L1036,1049 L1035,1042 L1048,1039 L1050,1046 L1060,1043 L1067,1079 L1059,1081 L1060,1086 L1044,1089 L1043,1084 L1034,1086 Z'),
 '<path id="abbey.nave" data-layer="landmarks" class="rm-s-decoration" d="M1036,1049 L1043,1084 M1050,1046 L1058,1081"/>'],
'pond-yard':[f'<path id="water.pond" data-layer="water" class="rm-f-pond" d="{P}"/>',
 '<path id="devils-finger" data-layer="landmarks" class="rm-f-rock rm-s-building" d="M1250,1040 L1256,1039 L1260,1043 L1259,1049 L1254,1051 L1249,1048 Z"/>'],
}
s=open(R+'decor.svg').read()
for k,v in g.items():
    s,n=re.subn(rf'(<g id="{k}"[^>]*>\n)',lambda m:m[1]+'\n'.join(v)+'\n',s); assert n==1
open(R+'out/decor.svg','w').write(s)
