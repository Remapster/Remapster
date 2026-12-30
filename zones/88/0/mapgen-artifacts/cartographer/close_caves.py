"""r0: E-11. Map ends at the palisade at J-3 (F005) and at the rocks in the two cave mouths at K-6."""
import pathlib, re
F = pathlib.Path(__file__).resolve().parent.parent / "out" / "drawing.svg"
s = F.read_text(encoding="utf-8")
def sub(a, b, n=1):
    global s
    assert s.count(a) == n, (a, s.count(a)); s = s.replace(a, b)
# J-3: floor-20 and the two walls
a = s.index("L1303,424 L1320,421"); e = "L1304,411 L1278,409"; b = s.index(e, a)
assert '"' not in s[a:b]
s = s[:a] + "L1303,424 L1303,418 L1298,411 L1278,409" + s[b+len(e):]
a = s.index('d="M1381,376 L1376,378'); b = s.index(e, a); assert '"' not in s[a+3:b]
s = s[:a] + 'd="M1298,411 L1278,409' + s[b+len(e):]
a = s.index("L1303,424 L1320,421"); b = s.index('"', a)
s = s[:a] + "L1303,424 L1303,418" + s[b:]
# K-6 west: wall-4 runs along the rocks to the end of wall-t741c4.1
sub('d="M1349,727 L1343,729 L1319,731', 'd="M1352,733 L1347,731 L1343,729 L1319,731')
sub("L1352,733 L1349,727 L1319,731", "L1352,733 L1347,731 L1343,729 L1319,731")
# K-6 east: the two walls meet at the foot of the rocks
sub('d="M1444,760 L1438,762 L1425,763', 'd="M1443,763 L1438,762 L1425,763')
sub('L1447,774 L1447,764"', 'L1447,774 L1445,768 L1443,763"')
sub("L1447,774 L1447,764 L1444,760 L1425,763", "L1447,774 L1445,768 L1443,763 L1438,762 L1425,763")
gone = ["floor-24","floor-25","floor-26"] + ["wall-%d" % i for i in range(86, 95)]
for i in gone:
    s, n = re.subn(r'<path id="%s" [^>]*/>\n' % i, "", s); assert n == 1, i
sub('<path id="wall-4" ', '<path id="wall-95" data-layer="walls" class="rm-s-wall_built" d="M1298,411 L1303,418"/>\n<path id="wall-4" ')
F.write_text(s, encoding="utf-8")
