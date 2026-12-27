p='scratch/draw.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a
    s=s.replace(a,b)
r("rings = [d(ground, True), d(hall_w + rest_w, True), d(hall_e + rest_e, True)]",
"""def area(p):
    return sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1]))


def hole(p):
    return d(p if area(p) * area(ground) < 0 else p[::-1], True)


rings = [d(ground, True), hole(hall_w + rest_w), hole(hall_e + rest_e)]""")
r("pil.append(d([(round(x), round(y)) for x, y in dp(r[:-1], .8)], True))","pil.append(hole([(round(x), round(y)) for x, y in dp(r[:-1], .8)]))")
r("d(g2_g1), 'wall-t8aea9'","d(g2_g1), 'wall-ta4af5'")
r("(1039, 906)","(1039, 908)")
r("M1000,908 L1012,908 L1012,906 L1039,906","M1000,908 L1039,908")
r("'M1012,906 L1039,906'","'M1012,908 L1039,908'")
r("M704,730 L727,730 L727,742 L704,742 Z', 'floor-11', covered='yes'","M704,730 L704,742 L724,742 L724,730 Z', 'floor-11'")
r("L1318,730 Z', 'floor-12'","L1318,730 Z', 'floor-12', covered='no'")
r("L{b},1128 Z', f'floor-{k+10}'","L{b},1128 Z', f'floor-{k+10}', covered='no'")
r("src = open(","""for k, (a, b) in enumerate([(948, 960), (986, 998), (1024, 1036)], 16):
    add(P, 'context', FF, f'M{a},810 L{a},782 L{b},782 L{b},810 Z', f'floor-{k}', covered='yes')

src = open(""")
open(p,'w').write(s)
