f='scratch/build.py'
s=open(f).read()
s=s.replace("""add('circuit','track','decorations','rm-f-road',D(outer+inner[::-1],True))
add('circuit','track-edge-outer','decorations','rm-s-detail',D(outer))
add('circuit','track-edge-inner','decorations','rm-s-detail',D(inner))
""","""def soft(q):
    # corners rounded: quadratic curves through the middles of the sides, on whole px
    mid=[(round((a[0]+b[0])/2),round((a[1]+b[1])/2)) for a,b in zip(q,q[1:])]
    return f'{q[0][0]},{q[0][1]} L{mid[0][0]},{mid[0][1]}'+''.join(f' Q{a[0]},{a[1]} {b[0]},{b[1]}' for a,b in zip(q[1:],mid[1:]))+f' L{q[-1][0]},{q[-1][1]}'
def halves(q):
    # the edges stop at the bridge, u 687 to 708, south side of the circuit
    ls=LineString(q).difference(box(687,1200,708,1340)); return [[(round(x),round(y)) for x,y in g.coords] for g in ls.geoms]
add('circuit','track','decorations','rm-f-road','M'+soft(outer)+' L'+soft(inner[::-1])+' Z')
for n,q in(('outer',outer),('inner',inner)):
    for k,h in zip(('west','east'),halves(q)): add('circuit',f'track-edge-{n}-{k}','decorations','rm-s-detail','M'+soft(h))
""")
s=s.replace("circ('circuit',f'hall-tower-south-{k}',gold,x,1231,11)","add('circuit',f'hall-tower-south-{k}','landmarks',gold,f'M{x-11},1232 L{x-11},1235 L{x-6},1242 L{x+6},1242 L{x+11},1235 L{x+11},1232 A11,11 0 0 0 {x-11},1232 Z')")
open(f,'w').write(s)
