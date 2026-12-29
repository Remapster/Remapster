s=open('scratch/build.py').read()
s=s.replace("per={a:[] for a in A}","per={a:[] for a in A}; per['walkways']=[]; per['basins']=[]")
s=s.replace("        runs=[]\n","        if len({a for a,_,_ in segs})>1:\n            per['walkways' if kind=='floor' else 'basins'].append(l); continue\n        runs=[]\n")
s=s.replace("s=open('drawing.svg').read()","""for a,name in (('basins','Basins'),('walkways','Walkways')):
    out.append(f'<g id="{a}" data-name="{name}">')
    for l in per[a]:
        zone=l.buffer(3.5); i=max((t.intersection(zone).length,i) for i,t in traced if i not in used)[1]; used.add(i)
        out.append(f'<path id="{i}" class="rm-s-wall_built" data-layer="walls" data-trace="waterways" d="{d(l.coords)}"/>')
    out.append('</g>')
s=open('drawing.svg').read()""")
open('scratch/build.py','w').write(s)
r=open('out/report.md').read()
r=r.replace("**Unsure**","**How the walls are grouped.** The long walls run unbroken through several areas, so they are in two groups of their own, `walkways` and `basins`. Each keeps the id of one traced line it follows. The floors are in a group per area.\n\n**Unsure**")
open('out/report.md','w').write(r)
