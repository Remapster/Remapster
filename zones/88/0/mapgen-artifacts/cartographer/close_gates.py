"""r0: E-11. Nothing behind the gates at E-7, E-11, H-11 and none of the lost way at C-8."""
import pathlib, re
F = pathlib.Path(__file__).resolve().parent.parent / "out" / "drawing.svg"
s = F.read_text(encoding="utf-8")
def sub(a, b):
    global s
    assert s.count(a) == 1, (a, s.count(a)); s = s.replace(a, b)
# floors end on the closing line
sub("L593,852 L582,838 L574,838 L571,841 L569,865", "L593,852 L587,845 L571,845 L569,865")
i = s.index("L563,1456 L553,1464 L542,1465"); j = s.index("L585,1463 L588,1458", i)
assert '"' not in s[i:j]
s = s[:i] + "L563,1456 " + s[j:]
sub("L969,1353 L977,1360 L983,1374 L995,1375 L997,1372 L999,1342 L993,1337 L976,1339 L951,1335", "L969,1353 L970,1338 L951,1335")
for i in ("floor-21","floor-22","floor-23","wall-80","wall-82","wall-83","wall-85","wall-70","wall-74","floor-28","wall-47","wall-48"):
    s, n = re.subn(r'<path id="%s" [^>]*/>\n' % i, "", s); assert n == 1, i
# the bank's west end, where the south tunnel began
sub('d="M437,1056 L428,1049 L412,1046"', 'd="M438,1052 L437,1056 L428,1049 L412,1046"')
F.write_text(s, encoding="utf-8")
