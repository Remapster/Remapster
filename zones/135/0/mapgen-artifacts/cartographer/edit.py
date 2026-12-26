import re
p='out/drawing.svg'; s=open(p).read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
def grp(gid,body):
    global s
    s,n=re.subn(r'(<g id="%s"[^>]*>\n).*?(</g>)'%gid,lambda m:m[1]+body+m[2],s,flags=re.S); assert n==1,gid
# main floor and road walls end at the new rocks
i=s.index('id="floor-1"'); j=s.index('/>',i); f=s[i:j]
m=re.search(r'L1323,1178 .*?L1320,1169 ',f); print(m[0]); assert len(m[0])<140
s=s[:i]+f.replace(m[0],'L1323,1178 L1325,1177 L1324,1170 L1323,1168 L1320,1169 ')+s[j:]
sub('L1323,1178 L1336,1172 L1343,1174"','L1323,1178 L1325,1177 L1324,1170 L1323,1168"')
sub('M1343,1162 L1338,1162 L1335,1165 L1328,1165 L1320,1169','M1323,1168 L1320,1169')
F='<path id="%s" data-layer="%s" class="%s" %sd="%s"/>\n'
U='data-unreached="1" '
grp('beaucedine-exit',
 F%('floor-12','context','rm-f-floor_field',U,'M1354,1182 L1354,1187 L1358,1190 L1358,1194 L1364,1200 L1368,1201 L1373,1206 L1382,1206 L1386,1205 L1392,1206 L1398,1203 L1405,1206 L1414,1206 L1418,1205 L1424,1206 L1430,1203 L1437,1206 L1440,1205 L1439,1194 L1432,1193 L1421,1198 L1416,1195 L1400,1193 L1389,1198 L1384,1195 L1371,1194 L1366,1187 L1366,1181 L1362,1178 L1362,1174 L1357,1168 L1352,1167 L1347,1162 L1338,1162 L1335,1165 L1338,1168 L1338,1172 L1344,1174 L1350,1175 Z')
 +F%('wall-43','walls','rm-s-wall',U,'M1347,1162 L1338,1162 L1335,1165 L1338,1168 L1338,1172 L1344,1174 L1350,1175'))
# castle: shut gate at x 526
sub('d="M534,939 L534,950 L514,950 L514,939 Z"','d="M534,939 L534,950 L526,950 L526,939 Z"')
sub('d="M514,939 L534,939"','d="M534,939 L526,939 L526,950 L534,950"')
s=re.sub(r'<path id="wall-16"[^>]*/>\n','',s)
grp('castle-exit',F%('floor-15','context','rm-f-floor_built',U,'M526,939 L526,950 L466,950 L466,939 Z'))
# tunnel: dead end
grp('uleguerand-exit',
 F%('floor-13','floor-L0','rm-f-paper','','M759,845 L762,844 L774,845 L782,848 L787,847 L788,850 L786,853 L774,853 L762,853 L759,852 Z')
 +F%('wall-44','walls','rm-s-trail','','M758,845 L762,844 L774,845 L782,848 L787,847 L788,850 L786,853 L774,853'))
open(p,'w').write(s)
