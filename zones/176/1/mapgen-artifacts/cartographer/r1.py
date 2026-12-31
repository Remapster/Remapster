import re
p='out/drawing.svg'; s=open(p).read()
def once(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
def drop(i):
    global s
    s,n=re.subn(r'<path id="%s"[^>]*/>\n'%i,'',s); assert n==1,i
def setd(i,d,pit=False):
    global s
    s,n=re.subn(r'(<path id="%s"[^>]*?)( d=")[^"]*'%i,lambda m:m[1]+(' data-pit="1"' if pit else '')+m[2]+d,s); assert n==1,i
for i in('ledge-41','ledge-42','wall-17'): drop(i)
# H-7: shelf is floor, pit from the inner rim
once('L1053,972 L1054,969 L1043,959 L1035,944 L1026,925 L1034,908 L1043,897 L1053,889 L1050,888','L1053,972 L1054,969 L1043,959 L1036,947 L1038,933 L1043,924 L1052,918 L1055,909 L1060,902 L1068,897 L1050,888')
setd('ledge-t68c4f','M1068,897 L1060,902 L1055,909 L1052,918 L1043,924 L1038,933 L1036,947 L1043,959 L1054,969 L1056,964 L1066,958 L1073,934 L1074,911 Z',True)
once('L1053,972 L1056,964"','L1053,972 L1054,969"')
# south chamber
setd('ledge-t25a07','M1240,1520 L1232,1526 L1229,1537 L1233,1550 L1241,1567 L1242,1590 L1247,1604 L1262,1611 L1275,1617 L1284,1612 L1268,1587 L1242,1534 Z',True)
setd('ledge-t295ee','M1270,1512 L1285,1516 L1300,1519 L1309,1525 L1320,1537 L1330,1567 L1327,1586 L1318,1593 L1310,1595 L1304,1589 L1287,1581 L1281,1574 L1277,1551 L1279,1524 Z',True)
setd('ledge-t5b001','M1240,1453 L1245,1476 L1245,1508 L1240,1520')
setd('ledge-1','M1338,1451 L1324,1466 L1307,1477 L1292,1482 L1279,1481 L1268,1494 L1265,1506 L1270,1512')
open(p,'w').write(s)
