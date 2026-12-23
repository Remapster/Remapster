s=open('scratch/make.py').read()
assert 'TUN=' not in s
s=s.replace("print('holes',","""# the two exit tunnels: 2 px wider on each side, so that their walls do not touch when drawn
TUN=unary_union([box(545,1300,694,1385),box(1000,1405,1092,1600)])
END=unary_union([box(500,1300,F.bounds[0],1345),box(1000,F.bounds[3],1092,1620)])
F=F.union(F.intersection(TUN).buffer(2)).difference(END).buffer(1).buffer(-1)
print('holes',""",1)
open('scratch/make.py','w').write(s)
s=open('scratch/emit.py').read()
a="rd=lambda p:(round(p[0]),round(p[1]))\n"; assert a in s
s=s.replace(a,a+"""# the flanks of the ramps: the pair of lines moved 1.5 px apart, so that the way between them stays open when drawn
def spread(l,others):
    out=[]
    for x,y in l.coords:
        p=Point(x,y); s=min(l.project(p),l.length-l.project(p)); k,d=min(((o,o.distance(p)) for o in others),key=lambda t:t[1])
        e=min((Point(l.coords[i]) for i in (0,-1)),key=p.distance)
        free=ring.distance(e)>9 and min(o.distance(e) for o in others)>6
        if free and s<45 and 4<d<13:
            q=k.interpolate(k.project(p)); w=1.5*min(1,(45-s)/15)/d; x+=(x-q.x)*w; y+=(y-q.y)*w
        out.append((x,y))
    return LineString(out)
kept=[spread(l,[o for o in kept if o is not l]) for l in kept]
""")
open('scratch/emit.py','w').write(s)
