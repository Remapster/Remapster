import re
from shapely.geometry import Polygon
P=lambda s:[tuple(map(int,a.split(','))) for a in s.split()]
f='out/drawing.svg';t=open(f).read()
rm="wall-88 wall-t291ac wall-t3097f wall-t4c568 wall-89 wall-tb7cc7 wall-97 wall-t511f2 wall-tbec1a wall-t17fe1 wall-t89bcf wall-tc88df wall-99 wall-90 wall-te3d3a wall-t90fc1 wall-66 wall-63 wall-40 wall-42 wall-56 wall-58".split()
for i in rm:
    t,n=re.subn(rf'<path id="{re.escape(i)}"[^>]*/>\n?','',t);assert n==1,i
for i in range(112,120):
    t,n=re.subn(rf'(<path id="wall-{i}")',r'\1 data-unreached="1"',t);assert n==1
subs=[("954,948 954,941 972,941 976,938","954,948 961,945 969,941 976,938"),
("1072,938 1075,941 1094,941 1094,948","1072,938 1079,941 1087,945 1094,948"),
("820,1082 813,1082 813,1100","820,1082 817,1091 813,1100"),
("813,1204 813,1222 820,1222","813,1204 815,1214 820,1222"),
("1203,1068 1203,1050 1196,1050","1203,1068 1201,1058 1196,1050"),
("1196,1190 1203,1190 1203,1175","1196,1190 1201,1183 1203,1175")]
subs=[(P(a),P(b)) for a,b in subs]
hits=[[] for _ in subs]
def fix(ident,d):
    first=d.split(' Z')[0] if ident.startswith('floor') else d
    closed=d.rstrip().endswith('Z')
    pts=[tuple(map(int,a)) for a in re.findall(r'(-?\d+),(-?\d+)',first)]
    for k,(a,b) in enumerate(subs):
        for A,B in((a,b),(a[::-1],b[::-1])):
            if closed:
                n=len(pts)
                for r in range(n):
                    q=pts[r:]+pts[:r]
                    if q[:len(A)]==A: pts=B+q[len(A):];hits[k].append(ident);break
            else:
                # the shore wall lost its stub: match A without the rock point
                if len(pts)>2:
                    rock=A[0] if A[0] in ((954,948),(1094,948),(820,1082),(820,1222),(1196,1050),(1196,1190)) else None
                    if rock and pts[:len(A)-1]==A[1:]: pts=B+pts[len(A)-1:];hits[k].append(ident)
                    rock=A[-1] if A[-1] in ((954,948),(1094,948),(820,1082),(820,1222),(1196,1050),(1196,1190)) else None
                    if rock and pts[-(len(A)-1):]==A[:-1]: pts=pts[:-(len(A)-1)]+B;hits[k].append(ident)
    return 'M'+' L'.join(f'{x},{y}' for x,y in pts)+(' Z' if closed else '')
def sub(m): 
    return m[1]+fix(m[2],m[3])+m[4]
t=re.sub(r'(<path id="([^"]+)"[^>]*? d=")([^"]+)(")',sub,t)
print(hits)
def swap(a,b):
    global t
    a,b=(' L'.join(x.split()) for x in(a,b));assert t.count(a)==1,a;t=t.replace(a,b)
swap("1319,1109 1326,1101 1319,1096 1319,1091 1331,1085 1337,1098 1347,1096","1319,1112 1325,1106 1334,1104 1340,1100 1347,1097")
swap("1174,1369 1183,1366 1184,1350 1190,1346 1187,1356 1195,1365","1174,1369 1180,1366 1181,1349 1185,1344 1190,1345 1190,1351 1188,1356 1195,1365")
open(f,'w').write(t)
