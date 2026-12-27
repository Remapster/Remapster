s=open('scratch/build.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("    if 8<q.area<3000: rings.append([(round(x),round(y)) for x,y in q.simplify(1).exterior.coords[:-1]])",
"""    if 8<q.area<45:
        x,y=round(q.centroid.x),round(q.centroid.y); rings.append([(x-4,y),(x-2,y-3),(x+2,y-3),(x+4,y),(x+2,y+3),(x-2,y+3)])
    elif q.area<3000 and q.area>8: rings.append([(round(x),round(y)) for x,y in q.simplify(.8).exterior.coords[:-1]])""")
r("for g in [bnd]+rk+led: W+=[l for l in lines(g) if l.length>2]",
"""under=Polygon([(892,1003),(901,1003),(901,1044),(892,1044)])
hid=[l for l in lines(bnd.intersection(under)) if l.length>2]
bnd=bnd.difference(under)
for g in [bnd]+rk: W+=[l for l in lines(g) if l.length>2]
nw=len(W); W+=led""")
r("nid={'wall':0,'floor':0}","nid={'wall':0,'floor':0,'ledge':0}")
r("for l in W:","for n,l in enumerate(W):\n    kd='ledge' if n>=nw else 'wall'")
s=s.replace("el(ar[0],'wall'","el(ar[0],kd").replace("el(ar[s],'wall'","el(ar[s],kd")
r("# bridge\n","# bridge\nfor l in hid: el('rope-bridge','wall','walls-hidden','rm-s-wall',D(l.coords))\n")
r("'918,1088 919,1100 925,1106 931,1104 940,1096 948,1088'","'918,1088 919,1099 925,1108 929,1120 936,1120 937,1106 942,1098 948,1088'")
r("'846,1152 847,1168 850,1184 900,1184 897,1174 891,1175 884,1166 877,1152'","'846,1152 847,1168 848,1184 888,1184 884,1166 877,1152'")
open('scratch/build.py','w').write(s)
