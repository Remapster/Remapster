s=open('scratch/build.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r('"940,733 940,741 928,749 927,749"','"927,749 928,749 940,741 940,733"')
r('"941,1059 940,1055 931,1043 925,1043"','"925,1043 931,1043 940,1055 941,1059"')
r("d(a + b, 1))","d(longer(a) + longer(b), 1))")
r("rot = lambda","""def longer(e, by=3):  # the logs lie 3 px on the ground at each end
    (x0, y0), (x1, y1) = e
    s = lambda v: (v > 0) - (v < 0)
    dx, dy = s(x1 - x0) * by, s(y1 - y0) * by
    return [(x0 - dx, y0 - dy), (x1 + dx, y1 + dy)]
rot = lambda""")
open('scratch/build.py','w').write(s)
