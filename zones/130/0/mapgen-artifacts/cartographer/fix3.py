p='scratch/gen.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a)
    s=s.replace(a,b)
r("                      + F_mid2 + [(1024, 1187), (1024, 1081)]))","                      + F_mid2[:2] + [(1024, 1182), (1024, 1081)]))")
r("[(1024, 1187)] + inner[1:-1]","[(1024, 1182)] + inner[1:-1]")
r("    wall(b, sd([(1053, 1187), (1053, 1274)]))\n","    wall(b, sd([(1053, 1187), (1053, 1274)]))\n    wall(b, sd([(1043, 1182), (1055, 1182)]))\n    wall(b, sd([(1043, 1281), (1057, 1281)]))\n")
r("rim = [(1024, 1281), (1053, 1281)] + S1 +","rim = [(1024, 1281), (1057, 1281)] + S1[2:] +")
r("# ---------------------------------------------------------------- outer islands","""# ledges beside the wide steps of the north-west middle island (elsewhere the outer walkway covers them)
wall('north-west', [(823, 687), (815, 690), (821, 698)])
wall('north-west', [(796, 704), (803, 700), (808, 707)])

# ---------------------------------------------------------------- outer islands""")
open(p,'w').write(s)
