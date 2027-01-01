p='out/drawing.svg'; s=open(p).read()
def r(a,b,n):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
# floor-1: along wall-t8b579, then up the pit's new east rim
r("L999,1218 L1000,1201 L1006,1200 L1014,1196 L1007,1192 L1002,1190 L1004,1181 L1000,1177","L999,1218 L1001,1203 L1002,1196 L1003,1189 L1002,1186 L1004,1181 L1002,1179 L1000,1177",1)
r('L999,1218 L1000,1201"','L999,1218 L1001,1203"',1)
r("M1000,1201 L1006,1200 L1014,1196 L1007,1192 L1002,1190 L1004,1181 L1000,1177","M1001,1203 L1002,1196 L1003,1189 L1002,1186 L1004,1181 L1002,1179 L1000,1177",1)
i=s.rindex("</g>")
s=s[:i]+'''<path id="ledge-1" class="rm-s-wall" data-layer="walls" d="M1003,1189 L1006,1191 L1009,1194 L1014,1196 L1008,1198 L1006,1200 L1001,1203"/>
<path id="ledge-ta27d2" class="rm-s-wall" data-layer="walls" d="M1002,1179 L1004,1177 L1005,1174 L1011,1174 L1014,1179 L1014,1184 L1009,1187 L1005,1187 L1003,1189"/>
'''+s[i:]
open(p,'w').write(s)
