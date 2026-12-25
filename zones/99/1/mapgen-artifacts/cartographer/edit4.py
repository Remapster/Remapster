import re
p='out/drawing.svg'; s=open(p).read()
def r(a,b,n):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
# chambers: octagon, 32 px wide, corners cut by 10
r('L1178,1006 L1171,1000 L1168,991 L1171,982 L1178,977 L1189,976 L1196,980 L1200,986','L1178,1008 L1168,998 L1168,986 L1178,976 L1190,976 L1200,986',1)
r('M1178,1006 L1171,1000 L1168,991 L1171,982 L1178,977 L1189,976 L1196,980 L1200,986','M1178,1008 L1168,998 L1168,986 L1178,976 L1190,976 L1200,986',1)
r('L1040,'if 0 else '1200,998 L1196,1003 L1190,1006','1200,998 L1190,1008',2)
r('L1178,1040 L1178,1006"','L1178,1040 L1178,1008"',1)
r('M1190,1006 ','M1190,1008 ',1)
r('1126,1169 L1133,1174 L1136,1183 L1133,1193 L1126,1199 L1115,1200 L1108,1196 L1104,1190','1126,1168 L1136,1178 L1136,1190 L1126,1200 L1114,1200 L1104,1190',2)
r('L1126,1069 L1126,1169"','L1126,1069 L1126,1168"',1)
r('L1104,1178 L1108,1172 L1114,1169 L1114,1069','L1104,1178 L1114,1168 L1114,1069',1)
r('M1114,1169 L1108,1172 L1104,1178','M1114,1168 L1104,1178',1)
r('L1114,1069 L1114,1169"','L1114,1069 L1114,1168"',1)
r('L1062,1104 L1069,1109 L1072,1117 L1071,1127 L1065,1134 L1056,1136 L1048,1134 L1042,1128 L1040,1118 L1043,1109 L1050,1104','L1062,1104 L1072,1114 L1072,1126 L1062,1136 L1050,1136 L1040,1126 L1040,1114 L1050,1104',1)
r('M1050,1104 L1043,1109 L1040,1118 L1042,1128 L1048,1134 L1056,1136 L1065,1134 L1071,1127 L1072,1117 L1069,1109 L1062,1104','M1050,1104 L1040,1114 L1040,1126 L1050,1136 L1062,1136 L1072,1126 L1072,1114 L1062,1104',1)
for i in ('wall-1','wall-t57526','wall-2','wall-tfe3a4','wall-4'):
    s,n=re.subn(r'(id="%s" data-layer="walls" class=")rm-s-wall"'%i,r'\1rm-s-wall_built"',s); assert n==1,i
# covered way
r('id="floor-7" data-layer="floor-L0" class="rm-f-floor_built"','id="floor-7" data-layer="floor-L0" class="rm-f-paper"',1)
r('id="floor-6" data-layer="context" class="rm-f-floor_built"','id="floor-6" data-layer="context" data-covered="yes" class="rm-f-paper"',1)
for i in ('wall-te142c','wall-t0fa1d'):
    r('id="%s" data-layer="walls" class="rm-s-wall_built"'%i,'id="%s" data-layer="walls" class="rm-s-trail"'%i,1)
r('data-covered="no"','data-covered="yes"',1)
r('id="floor-4" data-layer="context"','id="floor-4" data-layer="context" data-covered="yes"',1)
open(p,'w').write(s)
