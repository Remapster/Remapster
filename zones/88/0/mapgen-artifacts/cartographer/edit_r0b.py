"""r0, second pass: the caves at K-3 and K-6 and the C-8 tunnel as covered ways (E-08)."""
import pathlib
import re

F = pathlib.Path(__file__).resolve().parent.parent / "out" / "drawing.svg"
s = F.read_text(encoding="utf-8")


def swap(old, new):
    global s
    assert s.count(old) == 1, (old, s.count(old))
    s = s.replace(old, new)


for i in ("floor-24", "floor-25", "floor-26", "floor-30"):
    s, n = re.subn(r'<path id="%s" [^>]*/>\n' % i, "", s)
    assert n == 1, i

swap("L442,1059 L438,1062 L436,1066 L430,1066 L432,1060 L436,1053 Z",
     "L442,1059 L438,1062 L436,1066 L436,1074 L430,1074 L430,1066 L432,1060 L436,1053 Z")
swap('d="M442,1049 L436,1053 L432,1060 L430,1066"', 'd="M442,1049 L436,1053 L432,1060 L430,1066 L430,1074"')
swap('d="M442,1059 L438,1062 L436,1066"', 'd="M442,1059 L438,1062 L436,1066 L436,1074"')

caves = [("floor-24", "1381,376 1389,369 1403,367", "1384,382 1392,374 1404,372"),
         ("floor-25", "1349,727 1357,721 1371,719", "1352,733 1361,726 1372,725"),
         ("floor-26", "1444,760 1452,753 1467,751", "1447,764 1457,758 1468,757")]
out, n = [], 86
for fid, a, b in caves:
    a, b = a.split(), b.split()
    out.append(f'<path id="{fid}" data-layer="floor-L0" class="rm-f-paper" d="M{" L".join(a + b[::-1])} Z"/>')
    for side in (a, b):
        out.append(f'<path id="wall-{n}" data-layer="walls" class="rm-s-trail" d="M{" L".join(side)}"/>')
        n += 1
swap('</g>\n<g id="zegham-hill"', "\n".join(out) + '\n</g>\n<g id="zegham-hill"')

ids = re.findall(r' id="([^"]+)"', s)
assert len(ids) == len(set(ids)), "an id twice"
F.write_text(s, encoding="utf-8")
print("written")
