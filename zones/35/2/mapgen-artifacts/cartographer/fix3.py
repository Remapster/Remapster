p='scratch/build.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
# the placed drawing.svg is now the last drawing: keep only its head
r("s=open('drawing.svg').read()","s=open('drawing.svg').read(); s=s[:s.index('</defs>')+7]+'\\n</svg>\\n'")
r("def tee(t,w=9):","""# the shaft of the main building: ramp from the south rim up to a round platform
WELL_RAMP=WELL[:WELL.index((4,14))+1]+[(4,5),(6,3),(6,-3),(3,-6),(-3,-6),(-6,-3),(-6,3),(-4,5)]+WELL[WELL.index((-4,14)):]
def tee(t,w=9):""")
r("m.pits.append(xf('n',1024,1088)(WELL))","m.pits.append(xf('n',1024,1088)(WELL_RAMP))")
r("    a.cells.append(U(w,R(-10,63,10,94)))","    for k,x in (('n',64),('fx',-64)):\n        for y in (-4,4): a.late.append(at(k,x,0)([(54,y),(65,y)]))   # sides of the ramp to the ring\n    a.cells.append(U(w,R(-10,63,10,94)))")
r("s.extra=[]","s.late=[]")
r("        out.append('\\n'.join(o)+'\\n</g>')","        late.append((a,o)); out.append(o)")
r("    out=[]; k=defaultdict(int)","    out=[]; late=[]; k=defaultdict(int)")
r("    s=open('drawing.svg')","""    for a,o in late:        # numbered last, so that the other ids stay
        for l in a.late: o.append(f'<path id="{nid("ledge")}" class="rm-s-wall_built" data-layer="walls" d="{d(l)}"/>')
    out=['\\n'.join(o)+'\\n</g>' for o in out]
    s=open('drawing.svg')""")
open(p,'w').write(s)
