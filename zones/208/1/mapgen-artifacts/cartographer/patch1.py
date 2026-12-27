import pathlib
p = pathlib.Path(__file__).with_name("gen.py"); s = p.read_text()
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a); s = s.replace(a, b)
rep("864,1136 833,1130 810,1139 793,1152", "864,1136 846,1132 838,1142 824,1143 812,1138 793,1152")
rep("1316,1629 1323,1641 1326,1666", "1312,1628 1303,1632 1299,1641 1303,1650 1313,1650 1324,1648 1326,1666")
rep(''',
                   "1303,1633 1313,1633 1318,1641 1312,1650 1303,1651 1299,1642"''', "")
rep('data-layer="context" d=', 'data-layer="context"{"" if a == "square-hall" else COV} d=')
rep('out, nf, nw = [], 0, 0', '''COV = ' data-covered="no"'
fl["great-hall"][0] = (FB, fl["great-hall"][0][1].difference(Polygon(pil_n)).difference(Polygon(pil_s)))
out, nf, nw = [], 0, 0''')
p.write_text(s)
