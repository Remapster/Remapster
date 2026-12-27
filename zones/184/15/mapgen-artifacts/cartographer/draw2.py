import re
# points 'x,y'; '~r:x,y' an arc of radius r (clockwise) to x,y; '~~' the long way round
def P(s):
    out=[]
    for t in s.split():
        m=re.match(r'(~*)(?:(\d+):)?(\d+),(\d+)$',t); out.append((len(m[1]),m[2],int(m[3]),int(m[4])))
    return out
def d(p,first=True):
    s=f'M{p[0][2]},{p[0][3]}' if first else ''
    for k,r,x,y in p[1:]: s+=f' L{x},{y}' if not k else f' A{r},{r} 0 {k-1} 1 {x},{y}'
    return s.strip()
def cell(cy,x): return ' '.join(f'{x+a},{cy+b}' for a,b in((0,-15),(11,-26),(47,-26),(67,-6),(67,6),(47,26),(11,26),(0,15)))
C=[l.split('|') for l in f'''wall-tf47f0|576,881 881,881 881,836 873,810 873,782 908,747 988,747 1005,730 1005,704
-
wall-t8ed4b|1043,704 1047,730 1047,756 1015,788 937,788 921,804 911,836 911,881 1088,881 1118,873 1132,859 1137,832
wall-teb6bf|1137,832 1137,784 1168,753 1350,753 1390,739 1426,739 1466,753 1551,753 1560,744
wall-td48c1|1560,744 ~~57:1583,758
wall-1|1583,758 1558,783 1430,783
wall-ta50be|1430,783 1430,876
wall-t2ba8a|1430,876 ~56:1460,905 ~56:1490,907 1516,881 1602,881
wall-2|{cell(896,1602)}
wall-3|1602,911 1528,911 1515,924 ~56:1515,996 1528,1009 1602,1009
wall-4|{cell(1024,1602)}
wall-5|1602,1039 1516,1039 1490,1013 ~56:1464,1016 1400,1080 ~56:1387,1124 1400,1137 1474,1137
wall-6|{cell(1152,1474)}
wall-7|1474,1167 1388,1167 1362,1141 ~56:1304,1128 1295,1137 1295,1216
wall-tf3280|1295,1216 1303,1240 1303,1266 1266,1303 1240,1303 1210,1295 1042,1295 1009,1262 1009,1216 1001,1188 985,1172 966,1167 951,1167
wall-t8fe50|951,1167 ~57:841,1167
wall-tccb0a|841,1167 826,1167 805,1175 778,1175 745,1142 745,1118 749,1100 749,1088
-
wall-t1a1ef|787,1088 787,1113 803,1129 826,1137 841,1137
wall-tfc5f7|841,1137 ~57:951,1137
wall-ta98a9|951,1137 966,1137 984,1131 1017,1131 1047,1161 1047,1184 1039,1216 1039,1250 1054,1265 1210,1265 1242,1258 1258,1242 1265,1216
wall-tbff39|1265,1216 1265,1133 1291,1107 ~56:1289,1076 ~56:1258,1039 1130,1039
wall-t339ba|1130,1039 1078,1039 ~56:968,1024
wall-t5e0aa|968,1024 ~56:1078,1009
wall-8|1078,1009 1130,1009
wall-9|1130,1009 1258,1009 ~56:1289,972 ~56:1356,905 ~56:1386,876
wall-te5825|1386,876 1386,783
wall-t80fe0|1386,783 1184,783 1167,800 1167,832
wall-t3a0f3|1167,832 1175,856 1175,884 1140,919 1126,919 1088,911 576,911'''.split('\n')]
new={};ring='';last=None
for c in C:
    if c[0]=='-': last=None; continue
    p=P(c[1]); assert last in(None,p[0][2:]),c
    new[c[0]]=d(p); ring+=(' '+(d(p) if not ring else d(p,False) if last else 'L'+d(p)[1:])); last=p[-1][2:]
new['floor-1']=ring.strip()+' Z'
new['wall-tb78a3']='M1040,1034 A19,19 0 1 1 1043,1024'
new['wall-16']='M1078,1009 A56,56 0 0 1 1080,1024'
new['ledge-18']='M1043,1024 L1080,1024'
new['wall-17']='M1035,1008 L1056,978'
new['floor-2']='M1035,1008 A19,19 0 0 1 1043,1024 L1080,1024 A56,56 0 0 0 1056,978 Z'
new['floor-3']='M1005,704 L1005,668 L1043,668 L1043,704 Z'
new['floor-4']='M749,1088 L749,1050 L735,1036 L704,1036 L704,1006 L749,1006 L787,1044 L787,1088 Z'
s=open('out/drawing.svg').read()
for i,v in new.items():
    s,n=re.subn(r'(<path id="%s"[^>]* d=")[^"]*'%re.escape(i),lambda m:m[1]+v,s); assert n==1,(i,n)
s=re.sub(r'class="rm-s-wall"','class="rm-s-wall_built"',s).replace('class="rm-f-floor_field"','class="rm-f-floor_built"')
open('out/drawing.svg','w').write(s)
import json; json.dump(sorted(set(re.findall(r'<path id="([^"]+)"',s))),open('scratch/ids.json','w'))
print(set(re.findall(r'<path id="([^"]+)"',s))-set(new))
