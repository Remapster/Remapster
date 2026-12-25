import re
p='out/drawing.svg'; s=open(p).read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
def drop(i):
    global s
    s,n=re.subn(r'<path id="%s"[^>]*/>\n?'%i,'',s); assert n==1,i
N="L1460,688 L1459,680 L1462,671 L1460,660 L1469,663 L1478,660 L1486,665 L1495,667 L1505,662 L1514,659 L1523,662 L1529,659 L1530,650 L1526,640"
NB="L1537,641 L1546,640 L1549,647 L1543,654 L1542,664 L1547,673 L1543,681 L1528,680 L1521,686 L1512,684 L1502,683 L1495,686 L1486,681 L1479,685"
# K-5: floor-1 lists 1480,694 then 1463,695 -> reversed run
rev=lambda t:' '.join('L'+q for q in reversed(t.replace('L','').split()))
sub("L1480,694 L1463,695 L1461,704","L1480,694 "+rev(NB)+" "+rev(N)+" L1463,695 L1461,704")
drop('floor-4')
sub('d="M1463,695 L1461,704','d="M1479,685 '+rev(NB).split(' ',1)[1]+" "+rev(N)+' L1463,695 L1461,704')
sub('L1484,712 L1483,702 L1480,694"/>','L1484,712 L1483,702 L1480,694 L1479,685"/>')
# L-11
S="L1594,1384 L1592,1394 L1588,1402 L1591,1410 L1589,1418 L1597,1418 L1607,1419 L1616,1422 L1623,1416 L1632,1418"
SE="L1631,1408 L1632,1398 L1626,1399 L1620,1393 L1615,1388"
sub("L1588,1376 L1612,1375 L1608,1369",f"L1588,1376 {S} {SE} L1612,1375 L1608,1369")
drop('floor-6')
sub('L1591,1368 L1588,1376"/>',f'L1591,1368 L1588,1376 {S} {SE} L1612,1375"/>')
# B-8
E="L257,1012 L264,1009 L269,1004 L276,1003 L277,999 L270,995 L263,996 L259,1003 L249,1006"
sub("L249,1013 L249,1006 L234,1004",f"L249,1013 {E} L234,1004")
drop('floor-10')
sub('L220,1011 L249,1013"/>',f'L220,1011 L249,1013 {E}"/>')
# G-9 palisade, and what lies behind it in paler lines
def split(i,a,mid,b,new,first):
    global s
    m=re.search(r'<path id="%s"([^>]*) d="([^"]*)"/>'%i,s); d=m[2]; k=f"{a} {mid} {b}" if mid in d else None
    assert f"{a} {b}" in d
    x,y=d.split(f"{a} {b}"); one=x+a+" L"+mid; two="M"+mid+" "+b+y
    keep,far=(one,two) if first else (two,one)
    s=s.replace(m[0],f'<path id="{i}"{m[1]} d="{keep}"/>\n<path id="{new}"{m[1]} data-unreached="1" d="{far}"/>')
split('wall-t713fe','L885,1094','896,1096','L904,1098','wall-131',True)
split('wall-ta7fc6','L934,1100','938,1085' if 0 else '938,1090','L938,1090','wall-132',False) if 0 else None
m='L938,1090 L938,1080'
split('wall-ta7fc6','L938,1090','938,1085','L938,1080','wall-132',False)
sub('<path id="floor-5" ','<path id="floor-5" data-unreached="1" ')
i=s.index('</g>',s.index('wall-132'))
s=s[:i]+'<path id="wall-133" data-layer="walls" class="rm-s-wall_built" d="M896,1096 L906,1094 L908,1091 L924,1086 L927,1088 L938,1085"/>\n'+s[i:]
open(p,'w').write(s)
