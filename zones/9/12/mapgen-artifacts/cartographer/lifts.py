import re
p="out/drawing.svg"; s=open(p).read()
def mir(d):
    d=re.sub(r"0 ([01]) ([01]) (\d+),", lambda m:f"0 {m[1]} {1-int(m[2])} {m[3]},", d)
    return re.sub(r"(?<![A\d])(\d+),(\d+)", lambda m:f"{2048-int(m[1])},{m[2]}", d)
EDGE="L968,938 L976,936 L982,931 L988,929 L993,930 L997,933 L1000,937"
FL=f"M952,915 A21,21 0 1 1 968,915 {EDGE} L1004,947 L1005,965 L979,965 L979,950 A57,57 0 0 1 952,952 Z"
PIT="M952,952 A57,57 0 1 1 1000,937 L997,933 L993,930 L988,929 L982,931 L976,936 L968,938 L968,915 A21,21 0 1 0 952,915 Z"
IN="M952,907 A14,14 0 1 1 968,907"
FOOT="M979,965 L979,950 A57,57 0 0 1 952,952"
def setd(i,d,extra=""):
    global s
    s,n=re.subn(rf'(<path id="{re.escape(i)}"){"" }([^>]*?) d="[^"]*"/>', lambda m:f'{m[1]}{extra}{m[2]} d="{d}"/>', s); assert n==1,i
for f,(fl,w,ring,inner) in ((str,("floor-1","wall-1","wall-t286a6","wall-t18d87")),(mir,("floor-2","wall-2","wall-t0311e","wall-t68ae8"))):
    setd(fl,f(FL)); setd(w,f(PIT),' data-pit="1"'); setd(ring,f(FOOT)); setd(inner,f(IN))
# the foot of the round wall is a line of its own, not the traced ring
s=s.replace('id="wall-t286a6"','id="wall-3"').replace('id="wall-t0311e"','id="wall-4"')
setd("floor-5","M800,979 L832,979 L832,1005 L800,1005 Z")
setd("floor-8","M1248,979 L1216,979 L1216,1005 L1248,1005 Z")
open(p,"w").write(s)
