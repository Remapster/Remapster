import re
f='out/drawing.svg';s=open(f).read()
def swap(i,old,new):
    global s
    m=re.search(r'<path id="%s"[^>]*/>'%i,s); assert m,i
    e=m.group(0); assert e.count(old)==1,(i,old,e.count(old))
    s=s.replace(e,e.replace(old,new))
def add(after,x):
    global s
    m=re.search(r'<path id="%s"[^>]*/>\n'%after,s); s=s[:m.end()]+x+'\n'+s[m.end():]
W='<path id="%s" data-layer="walls" class="%s" d="%s"/>'
# L-10 (east-valley-blocked)
swap('floor-1','L1525,1273 L1528,1283 L1531,1287 L1541,1290 L1545,1288 L1555,1290 L1560,1287 L1567,1289 L1574,1286 L1576,1280 L1576,1276 L1570,1267 L1557,1269 L1555,1273 L1552,1273 L1533,1266 L1528,1267 L1521,1265','L1525,1273 L1525,1266 L1521,1265')
swap('wall-10','M1574,1286 L1576,1280 L1576,1276 L1570,1267 L1557,1269 L1555,1273 L1552,1273 L1533,1266 L1528,1267 L1521,1265','M1525,1266 L1521,1265')
swap('wall-16',' L1528,1283 L1531,1287 L1541,1290 L1545,1288 L1555,1290 L1560,1287 L1567,1289 L1574,1286','')
add('wall-16',W%('wall-134','rm-s-wall','M1525,1266 L1525,1273'))
# H-9 (ground-behind-wall-h9)
cliff='L954,1071 L970,1070 L975,1076 L988,1074 L1005,1070 L1007,1072'
swap('floor-1','L954,1073 L957,1078 L952,1088 L952,1123 L959,1132 L964,1134 L970,1133 L978,1139',cliff+' L991,1088 L992,1126 L978,1139')
swap('wall-13',' L954,1073 L957,1078 L952,1088 L952,1123 L959,1132 L964,1134 L970,1133 L978,1139 ',' L954,1071"/>\n<path id="wall-135" data-layer="walls" class="rm-s-wall" d="M978,1139 ')
swap('ledge-339','M954,1071 L970,1070 L973,1075','M'+cliff[1:])
swap('ledge-te08fe','L1005,1069 L978,1076 L973,1075','L1007,1072')
# F001
swap('floor-120','L757,731 L765,728','L757,731 L763,729 L765,728')
swap('floor-120','L761,783 L769,782','L761,783 L767,783 L769,782')
swap('wall-123','L765,728','L765,728 L763,729')
swap('wall-125','L769,782','L769,782 L767,783')
open(f,'w').write(s)
