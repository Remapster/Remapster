s=open('scratch/build.py').read()
s=s.replace("""        b=b.difference(Point(p).buffer(W,cap_style='square').intersection(halls.boundary.buffer(.01)))
""","""        if g.boundary.distance(Point(p))<.5:
            x,y=p; h=LineString([(x-W,y),(x+W,y)]); v=LineString([(x,y-W),(x,y+W)])
            b=b.difference(h if g.boundary.intersection(h).length>17 and halls.boundary.intersection(h).length>17 else v)
""")
s=s.replace("""            for s in(-1,1): L.append(LineString([(x+s*W,y),(x+s*D,y)] if o=='h' else [(x,y+s*W),(x,y+s*D)]))
""","""            for s in(-1,1):
                a,z=((x+s*W,y),(x+s*D,y)) if o=='h' else ((x,y+s*W),(x,y+s*D))
                for l in L:
                    c=list(LineString(l).simplify(.1).coords)
                    if a in c:
                        k=c.index(a); L.remove(l); u,w=c[:k+1],c[k:]
                        dg=lambda q,r:abs(q[0]-r[0])>.1 and abs(q[1]-r[1])>.1
                        if dg(u[-2],a): u.append(z)
                        else: w.insert(0,z)
                        L+=[LineString(u),LineString(w)]; break
                else: raise SystemExit(('jamb',x,y,s))
""")
open('scratch/build.py','w').write(s)
