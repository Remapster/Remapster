import math,re,sys
r=float(sys.argv[1]); a2=float(sys.argv[2])
p='scratch/build.py';t=open(p).read()
i=t.index('floor("floor-2"');j=t.index('wall("wall-te8763"')
def q(r,a,s): return (round(1024+s*r*math.sin(math.radians(a))),round(1228+r*math.cos(math.radians(a))))
def pts(s,c): return [c]+[(703,1549) if s<0 else (1345,1549)]+[q(454,a2,s),q(r,a2,s),q(r,41,s)]
t=t[:i]+'floor("floor-2",d(*%r,close=True),"context")\nfloor("floor-3",d(*%r,close=True),"context")\n'%(pts(-1,(775,1477)),pts(1,(1273,1477)))+t[j:]
open(p,'w').write(t)
