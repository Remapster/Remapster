p='scratch/gen.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)>=1,a
    s=s.replace(a,b)
r("polar(296, -4), polar(284, -4), polar(284, 4), polar(296, 4)","polar(296, -4), polar(277, -4), polar(277, 4), polar(296, 4)")
r("polar(284, -4), polar(248, -4), polar(248, 4), polar(284, 4)","polar(277, -4), polar(241, -4), polar(241, 4), polar(277, 4)")
r("polar(262, -7), polar(268, -11), polar(284, -11), polar(284, -4)","polar(254, -7), polar(261, -11), polar(277, -11), polar(277, -4)")
r("polar(262, 7), polar(268, 11), polar(284, 11), polar(284, 4)","polar(254, 7), polar(261, 11), polar(277, 11), polar(277, 4)")
r("(1353, 1000), (1353, 995), (1360, 995), (1360, 1000), (1373, 1000)","(1353, 1000), (1368, 1000)")
r("(1353, 1007), (1353, 1011), (1360, 1011), (1360, 1007), (1373, 1007)","(1353, 1007), (1368, 1007)")
open(p,'w').write(s)
