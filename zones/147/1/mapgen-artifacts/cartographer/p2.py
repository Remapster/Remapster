s=open("scratch/build.py").read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r('''g["plateau","Plateau"]=''','''import os
if os.environ.get("CUT"): land=land.difference(unary_union([Polygon(l) for l in ctx+(stf if os.environ["CUT"]=="2" else [])]))
g["plateau","Plateau"]=''')
a=s.index("wz=box(");b=s.index('t=open("drawing.svg")')
s=s[:a]+'''nw=min((l for l in outer),key=lambda l:0)
oe=[p for l in outer for p in (ir(l)[0],ir(l)[-1]) if p[0]==W];print("hill ends",oe)
top=min(oe,key=lambda p:p[1]);bot=max(oe,key=lambda p:p[1])
band=Polygon([top,(W2,top[1]-14),(W2,bot[1]+10),bot])
mb=MU.intersection(band);pl=band.difference(MU)
g["way-to-pashhow","Way to Pashhow Marshlands"]=[el("floor","context",F,PP(q)) for q in [*parts(pl),*parts(mb)] if q.area>20]
for q in M:
    for l in lines(LineString(q.exterior.coords).intersection(band)): g["way-to-pashhow","Way to Pashhow Marshlands"].append(el("wall","walls","rm-s-wall",P(ir(l))))
'''+s[b:]
open("scratch/build.py","w").write(s)
