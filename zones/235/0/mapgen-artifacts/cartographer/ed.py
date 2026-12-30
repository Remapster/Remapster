p='out/drawing.svg'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
# hall out of floor-7: the hole now reaches the porch's round front
r('M606,954 L582,958 L566,968 L557,984 L557,998 L562,1020 L562,1080 L557,1101 L557,1115 L566,1132 L582,1141 L606,1146 Z',
  'M640,955 L606,954 L582,958 L566,968 L557,984 L557,998 L562,1020 L562,1080 L557,1101 L557,1115 L566,1132 L582,1141 L606,1146 L640,1144 L646,1132 L647,1122 L645,1112 L653,1103 L660,1090 L665,1074 L668,1056 L667,1040 L662,1022 L655,1005 L644,992 L647,982 L646,968 Z')
r('<path id="wall-t64e6c" data-layer="walls" class="rm-s-wall_built" d="M606,954 L606,1146"/>\n',
  '<path id="wall-strip-north" data-layer="walls" class="rm-s-wall_built" d="M634,947 L634,954"/>\n'
  '<path id="wall-strip-south" data-layer="walls" class="rm-s-wall_built" d="M647,1144 L647,1152"/>\n')
# gates
g=[('nw','M1023,766 L1030,756 L1040,756 L1040,765'),('ne','M1089,765 L1082,756 L1073,756 L1073,765'),
   ('sw','M1023,898 L1030,908 L1040,908 L1040,899'),('se','M1089,898 L1082,908 L1073,908 L1073,899')]
a='</g>\n<g id="firewater-circle"'
r(a,''.join(f'<path id="wall-gate-{i}" data-layer="walls" class="rm-s-wall_built" d="{d}"/>\n' for i,d in g)+a)
# F053: arcs of radius 27 round (784,1275) (730,1330) (676,1385)
A=lambda *q:' '.join('A27,27 0 0 1 %d,%d'%x for x in q)
c1='L787,1248 '+A((811,1275),(784,1302),(774,1300))
r('L806,1268 L811,1277 L809,1288 L803,1296 L795,1301 L784,1303 L774,1300',c1,3)
c2=A((757,1330),(730,1357),(719,1355))
r('L753,1324 L757,1332 L755,1343 L748,1352 L737,1357 L726,1356 L720,1354','L755,1321 '+c2,3)
c3=A((703,1385),(676,1412),(650,1392))
r('L701,1374 L703,1385 L701,1396 L695,1405 L687,1410 L676,1413 L666,1408','L701,1374 '+c3,3)
open(p,'w').write(s)
