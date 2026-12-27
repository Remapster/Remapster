import json
s=open('scratch/draw.py').read()
s=s.replace("poly([(1103,1071),(1109,1075),(1113,1085),(1114,1104),(1104,1104),(1104,1079)],CTX)","poly([(1098,1072),(1107,1074),(1113,1084),(1114,1104),(1104,1104),(1104,1084),(1098,1081)],CTX)")
open('scratch/draw.py','w').write(s)
o=[]
def br(g,n,f,ls):
    o.append((g,f'<path id="floor-{n}" class="rm-f-floor_built" data-layer="floor-L1" d="M{" L".join(f)} Z"/>'))
    for i,l in enumerate(ls): o.append((g,f'<path id="wall-5{n}{i}" class="rm-s-wall_built" data-layer="walls" d="M{" L".join(l)}"/>'))
def rect(g,n,x0,y0,x1,y1,v=0):
    a,b,c,d=f'{x0},{y0}',f'{x1},{y0}',f'{x1},{y1}',f'{x0},{y1}'
    br(g,n,[a,b,c,d],[[a,d],[b,c]] if v else [[a,b],[d,c]])
rect('river',101,1045,858,1068,866); rect('river',102,796,1045,804,1068,1); rect('river',103,1109,1052,1131,1060); rect('river',104,1173,1242,1196,1250)
p='1245,1058 1242,1034 1235,1028 1238,1018 1233,1012 1238,1003 1245,1002 1252,1009 1261,1008 1265,1014 1262,1023 1254,1023 1251,1029 1248,1036 1252,1058'.split()
br('east',105,p,[p])
p='1024,1069 996,1060 993,1069 1021,1079'.split(); br('abbey-hill',106,p,[p])
for i,l in enumerate(('M1090,1070 L1098,1072','M1090,1083 L1098,1081')): o.append(('abbey-hill',f'<path id="ledge-{9500+i}" class="rm-s-wall" data-layer="walls" d="{l}"/>'))

o.append(('abbey-hill','<path id="floor-107" class="rm-f-paper" data-layer="floor-L0" d="M1098,1072 L1107,1074 L1113,1084 L1114,1102 L1104,1102 L1104,1084 L1098,1081 Z"/>'))
o.append(('cavern-mouths','<path id="wall-9601" class="rm-s-trail" data-layer="walls" d="M1098,1072 L1107,1074 L1113,1084 L1114,1102"/>'))
o.append(('cavern-mouths','<path id="wall-9602" class="rm-s-trail" data-layer="walls" d="M1098,1081 L1104,1084 L1104,1102"/>'))
json.dump(o,open('scratch/l1.json','w'))
