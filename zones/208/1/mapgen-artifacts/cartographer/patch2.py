import pathlib
p = pathlib.Path(__file__).with_name("gen.py"); s = p.read_text()
a = "1280,1618 1312,1628 1303,1632 1299,1641 1303,1650 1313,1650 1324,1648 1326,1666"
assert s.count(a) == 1
p.write_text(s.replace(a, "1280,1618 1301,1624 1303,1632 1299,1641 1304,1650 1314,1652 1325,1656 1326,1666"))
