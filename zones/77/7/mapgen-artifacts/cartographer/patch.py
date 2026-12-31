from pathlib import Path
p = Path(__file__).with_name('build.py'); s = p.read_text()
s = s.replace("rim = unary_union(", """# the lines of chamber and corridor meet in the middle of the doorway, not at a corner
for c, k, b in [('d6','f6',(639,755,650,781)),('d10','f10',(639,1267,650,1293)),('f4','h4',(895,499,906,525)),('f4','f6',(755,639,781,650)),
    ('f12','h12',(895,1523,906,1549)),('f12','f10',(755,1398,781,1409)),('j4','h4',(1142,499,1153,525)),('j4','j6',(1267,639,1293,650)),
    ('j12','h12',(1142,1523,1153,1549)),('j12','j10',(1267,1398,1293,1409)),('h8','j8',(1151,1011,1162,1037)),('l8','j8',(1398,1011,1409,1037)),
    ('l8','l6',(1523,886,1549,897)),('l8','l10',(1523,1151,1549,1162)),('j6','l6',(1408,755,1418,781)),('j10','l10',(1408,1267,1418,1293))]:
    a = 'corridor-' + c if c in ('j6', 'j10') else 'chamber-' + c
    A[a] = (A[a][0], A[a][1].difference(box(*b)))
    k = 'corridor-' + k
    A[k] = (A[k][0], A[k][1].union(box(*b)))
rim = unary_union(""", 1)
p.write_text(s)
r = Path(__file__).resolve().parent.parent/'out/report.md'
r.write_text(r.read_text() + """- `measure.py drops` could not run: it stops with a TopologyException at (1398, 1240), from the floor data. I looked for drops in the steps picture and along lines of heights instead: there are none but at walls and pillars.
""")
