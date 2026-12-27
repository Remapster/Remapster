p='scratch/draw.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("w_inner = [(704, 730)]","# compose fades a way past only from 28 px on: this one starts at x 695, as the cavern's wall is near (F007)\nw_inner = [(695, 730)]")
r("(694.7, 742.3)) + [(704, 742)]","(694.7, 742.3))")
r("M704,730 L704,742 L722,742 L722,730 Z","M695,730 L695,742 L724,742 L724,730 Z")
open(p,'w').write(s)
