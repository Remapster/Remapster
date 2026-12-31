exec(open('scratch/trees.py').read().split("L=[(i,LineString(p))")[0])
W=[(i,c,LineString(p+([p[0]] if z else []))) for i,c,p,z in paths('drawing.svg') if 'rm-s' in c]
for n,r in {'nowA':[(1245,1023),(1402,973)],'nowB':[(960.5,1440),(852,1445)],'A':[(1245,1023),(1272,986),(1345,985),(1400,976)],'B':[(960.5,1440),(1050,1386),(1062,1386)]}.items():
    l=LineString(r);print(n)
    for i,c,w in W:
        if w.intersects(l): print('  crosses',i,c,w.intersection(l).wkt[:120])
        elif w.distance(l)<12: print('  near',i,round(w.distance(l),1))
    print('  trees',[(k,round(poly(v).distance(l),1)) for k,v in T.items() if poly(v).distance(l)<8])
b=box(1068,1360,1180,1412);print('box B',[(i,round(w.distance(b),1)) for i,c,w in W if w.distance(b)<12])
