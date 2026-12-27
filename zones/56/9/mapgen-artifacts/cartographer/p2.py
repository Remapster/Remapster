s=open('scratch/build.py').read()
def r(a,b):
    global s; assert a in s,a; s=s.replace(a,b)
r("o=P.buffer(-6,join_style=2).buffer(6,join_style=2)","o=P.buffer(-7).buffer(7.5)\no=o.intersection(P)")
r("def ends_to_wall(l):","""TARGET=[(781,1148),(780,1094),(883,1027),(882,1082),(902,1101),(957,1102),(890,1203),(835,1202),(1165,954),(1165,900),(1267,902),(1266,957)]
def ends_to_wall(l):
    c=[(round(x),round(y)) for x,y in l.coords]
    for k in (0,-1):
        t=min(TARGET,key=lambda q:Point(q).distance(Point(c[k]))); q=nearest_points(wall,Point(t))[0]
        vs=[v for r in [P.exterior,*P.interiors] for v in r.coords if q.distance(Point(v))<4]
        q=min(vs,key=lambda v:q.distance(Point(v))) if vs else q.coords[0]
        q=(round(q[0]),round(q[1])); print('bank end',c[k],'->',q)
        while len(c)>3 and Point(c[k]).distance(Point(q))<5: c.pop(k)
        c=[q]+c if k==0 else c+[q]
    return c
def ends_old(l):""")
r("""                if y.length>5: add(""","""                if lay=='walls' and y.length>5 and not y.is_ring:
                    c=list(y.coords)
                    for k in (0,-1):
                        q=nearest_points(meet,Point(c[k]))[0]
                        if .5<q.distance(Point(c[k]))<8: c=[q.coords[0]]+c if k==0 else c+[q.coords[0]]
                    y=LineString(c)
                if lay=='walls' and y.length>5: add(""")
r("ledg=unary_union([l for _,l in ledges])","ledg=unary_union([l for _,l in ledges])\nmeet=unary_union([l.difference(cut) for _,l in ledges]+[q.exterior for q in rock.values()]+[LineString(c) for c in ([(829,1064),(829,1112)],[(837,1064),(837,1112)],[(872,1148),(920,1148)],[(872,1157),(920,1157)])])")
open('scratch/build.py','w').write(s)
