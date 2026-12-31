s=open("scratch/build.py").read()
a=s.index("    w=g.boundary.difference(M)"); b=s.index("    for id,p in part.get(a,[])")
s=s[:a]+s[b:]
s=s.replace('s=open("drawing.svg").read()','''U=unary_union([Polygon(g.exterior) for _,g in A.values()]); assert U.geom_type=="Polygon"
out.append('<g id="outer-walls" data-name="Outer walls">')
for r in [U.exterior,*U.interiors]:
    n+=1; c=list(Polygon(r).simplify(0).exterior.coords)[:-1]
    if (c[0][0]==c[1][0]==c[-1][0]) or (c[0][1]==c[1][1]==c[-1][1]): c=c[1:]
    print(n,len(c),Polygon(c).bounds)
    out.append(f'<polygon id="wall-{n}" class="rm-s-wall_built" data-layer="walls" points="{f(c)}"/>')
out.append("</g>")
s=open("drawing.svg").read()''')
open("scratch/build.py","w").write(s)
