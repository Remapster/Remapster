import math,sys
r=float(sys.argv[1]); a2=float(sys.argv[2]); a3=float(sys.argv[3])
p='scratch/build.py';t=open(p).read()
i=t.index('floor("floor-2"');j=t.index('wall("wall-te8763"')
def q(r,a,s): return (round(1024+s*r*math.sin(math.radians(a))),round(1228+r*math.cos(math.radians(a))))
W=[(775,1477),(703,1549),(757,1595),(817,1513),(796,1494)]
E=[(1273,1477),(1345,1549),q(454,a2,1),q(r,a3,1)]
t=t[:i]+'floor("floor-2",d(*%r,close=True),"context")\nfloor("floor-3",d(*%r,close=True),"context")\n'%(W,E)+t[j:]
open(p,'w').write(t)
