p='out/drawing.svg'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
import re
def drop(i):
    global s
    s,n=re.subn(r'<path id="%s"[^>]*/>\n'%i,'',s); assert n==1
for i in ('floor-4','floor-7','floor-9'): drop(i)
# west: on to the barricade, wall across
r('d="M1036,934 L1012,933','d="M1088,934 L1036,934 L1012,933',2)
r('L1012,922 L1036,922 Z"','L1012,922 L1036,922 L1088,922 Z"')
r('L1012,922 L1036,922"','L1012,922 L1036,922 L1088,922 L1088,934"')
# east: corridor, door _2k4, chamber, door _2k5
low='L1628,998 L1603,998 L1602,996 L1598,996 L1597,998 L1587,998 L1582,1005 L1575,1009 L1564,1011 L1554,1010 L1550,1003 L1549,990 L1550,984 L1554,978 L1562,973 L1562,964 L1563,960'
up='L1571,960 L1573,964 L1574,975 L1582,980 L1588,986 L1597,986 L1598,988 L1602,988 L1603,986 L1628,986'
r('L1704,998 L1704,986 L1738,986','L1704,998 '+low+' '+up+' L1704,986 L1738,986')
r('L1735,998 L1704,998"','L1735,998 L1704,998 '+low+'"')
r('L1738,986 L1704,986"','L1738,986 L1704,986 '+' '.join(reversed(up.split()))+'"')
# south: on to door _2k6
r('L1510,1021 L1499,1021 L1499,1034','L1510,1021 L1510,964 L1508,960 L1500,960 L1498,964 L1498,985 L1499,1021 L1499,1034')
r('L1508,1045 L1510,1021"','L1508,1045 L1510,1021 L1510,964 L1508,960"')
r('d="M1499,1021 L1499,1034','d="M1500,960 L1498,964 L1498,985 L1499,1021 L1499,1034')
c='<path id="auto" data-layer="context" class="rm-f-floor_field" data-covered="no" d="%s"/>\n'
def add(g,i,d):
    global s
    k=s.index('<g id="%s"'%g); k=s.index('\n',k)+1
    s=s[:k]+c.replace('auto',i)%d+s[k:]
add('east-tunnels','floor-11','M1563,960 L1561,956 L1561,924 L1573,924 L1573,956 L1571,960 Z')
add('south-tunnel','floor-12','M1500,960 L1498,956 L1498,924 L1510,924 L1510,956 L1508,960 Z')
open(p,'w').write(s)
