p='out/drawing.svg'; s=open(p).read()
def r(a,b,n):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r(' data-pit="1"','',4)
# old edge (wall end .. next wall start), new edge between them
C=[("1243,1098","1234,1097 1229,1099 1225,1104 1224,1108","1226,1117","1247,1104 1238,1104 1235,1107 1232,1111 1229,1114 1227,1117"),
("1051,1098","1043,1097 1038,1098 1033,1104 1032,1109","1034,1117","1055,1104 1046,1104 1043,1107 1040,1111 1037,1114 1035,1117"),
("859,1289","850,1289 845,1291 841,1296 840,1302","842,1309","863,1296 854,1296 851,1299 848,1303 845,1306 843,1309"),
("933,1142","937,1142 942,1143 947,1140 952,1133","950,1123","929,1136 938,1136 941,1133 944,1129 947,1126 949,1123")]
j=lambda t:" L".join(t.split())
for a,old,b,new in C:
    first,last=new.split()[0],new.split()[-1]
    r(f'M{a} L{j(old)} L{b} ', f'M{j(new)} ',1)          # the closed line
    r(f'L{a} L{j(old)} L{b} ', f'L{a} L{j(new)} ',1)     # the floor
    r(f'L{a}"', f'L{a} L{first}"',1)                     # the wall up to it
    r(f'M{b} ', f'M{last} ',1)                           # the wall on from it
open(p,'w').write(s)
