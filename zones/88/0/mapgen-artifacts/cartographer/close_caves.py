"""r0: a line across the end of the caves at K-3 and K-6."""
import pathlib, re
F = pathlib.Path(__file__).resolve().parent.parent / "out" / "drawing.svg"
s = F.read_text(encoding="utf-8")
n = max(int(x) for x in re.findall(r' id="wall-(\d+)"', s))
for side, a, b in (("wall-87", "1403,367", "1404,372"), ("wall-89", "1371,719", "1372,725"), ("wall-91", "1467,751", "1468,757")):
    el = re.findall(r'<path id="%s" [^>]*/>\n' % side, s)
    assert len(el) == 1 and b in el[0]
    n += 1
    s = s.replace(el[0], el[0] + f'<path id="wall-{n}" data-layer="walls" class="rm-s-trail" d="M{a} L{b}"/>\n')
    print(n, a, b)
F.write_text(s, encoding="utf-8")
