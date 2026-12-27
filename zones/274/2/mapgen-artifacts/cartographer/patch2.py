import re
s=open('scratch/build.py').read()
# necks cut into the floor
s=s.replace("print(len(opens),'openings')","""print(len(opens),'openings')
N=5
def neck(g,x,y,dx,dy):
    for t in(-1,1):
        a=(x+t*D*abs(dy),y+t*D*abs(dx)); b=(x+t*(W+1)*abs(dy)+N*dx,y+t*(W+1)*abs(dx)+N*dy)
        g=g.difference(box(min(a[0],b[0]),min(a[1],b[1]),max(a[0],b[0]),max(a[1],b[1])))
    return g
shaft=box(980,980,1124,1124)
for k,(nm,g) in P.items():
    for x,y in opens:
        if g.boundary.distance(Point(x,y))>.5 or shaft.distance(Point(x,y))<.5: continue
        for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
            if g.contains(Point(x+2*dx,y+2*dy)) and not g.contains(Point(x-2*dx,y-2*dy)): g=neck(g,x,y,dx,dy); break
        else: raise SystemExit(('neck',x,y))
    for (x,y),(dx,dy) in jamb:
        if g.contains(Point(x,y)): g=neck(g,x,y,dx,dy)
    P[k]=(nm,snapi(g))""")
s=re.sub(r"jamb=\[.*\]","jamb=[((1628,887),(0,1)),((1217,540),(-1,0)),((1409,1244),(-1,0)),((860,1409),(0,-1)),((439,1052),(1,0))]",s)
s=s.replace(">17 and halls",">11 and halls").replace("h).length>17 else","h).length>11 else")
i=s.index("    for (x,y),o in jamb:"); j=s.index("    group(i,nm,g,L)")
s=s[:i]+s[j:]
open('scratch/build.py','w').write(s)
