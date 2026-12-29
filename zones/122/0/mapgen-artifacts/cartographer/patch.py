s=open('scratch/build.py').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)>=1,a
    s=s.replace(a,b)
rep("from shapely.ops import unary_union","from shapely.ops import unary_union,linemerge\nfrom shapely.geometry import LineString")
rep("def floor(a,g,layer,cls,extra=''):\n    gs=g.geoms if hasattr(g,'geoms') else [g]\n","""ALL=[]
def cutline(a,p,cls,g,layer='walls',inside=False,extra='',pre='wall',mn=5):
    # the part of a line outside (or inside) a shape
    l=LineString(p); l=l.intersection(g) if inside else l.difference(g)
    if l.geom_type=='MultiLineString': l=linemerge(l)
    for q in (l.geoms if hasattr(l,'geoms') else [l]):
        if q.geom_type=='LineString' and q.length>=mn: line(a,list(q.coords),cls,layer,extra=extra,pre=pre)
def floor(a,g,layer,cls,extra=''):
    ALL.append(g)
    g=g.buffer(-.6,join_style=2).buffer(.6,join_style=2)
    gs=g.geoms if hasattr(g,'geoms') else [g]
""")
rep("    floor(a,low.difference(ring),'floor-L0',FB)\n","""    cover=unary_union([ring,alc,up:=unary_union([G(T(s)) for s in(A44,A28,A53)])])
    vis=low.difference(cover.buffer(.5)); vis=[g for g in(vis.geoms if hasattr(vis,'geoms') else [vis]) if g.area>450]
    vis=unary_union(vis) if vis else Polygon()
    if not vis.is_empty: floor(a,vis.buffer(1,join_style=2).difference(cover),'floor-L0',FB)
""")
rep("    for s in(U20,U26,U30): line(a,T(s),B,'walls-hidden')","""    vb=vis.buffer(1.5)
    for s in(U20,U26,U30):
        cutline(a,T(s),B,vb,'walls-hidden')
        cutline(a,T(s),B,vb,inside=True)
    line(a,T('681,610 688,634'),B,pre='ledge')""")
rep("C2='663,1191 693,1197 724","C2='667,1178 693,1197 693,1202 724")
rep("    line(m,T(CHL),B)\n","    cutline(m,T(CHL),B,band); cutline(m,T(CHL),B,band,'walls-hidden',inside=True)\n")
rep("550,1231 541,1262'),W,pre='ledge'); line(m,T('532,1279 532,1290","550,1231 541,1262 532,1290")
rep("970,828 983,839 998,850 998,877','998,915 998,1299 991,1303","970,828 983,839 998,850 998,1299 991,1303")
# pale lines last, cut by all floor
rep("def pale(p,cls=W): line('surroundings',p,cls,extra=' data-unreached=\"1\"')","PALE=[]\ndef pale(p,cls=W): PALE.append((p,cls))")
rep("head=open('drawing.svg')","fl=unary_union([g.buffer(.3) for g in ALL])\nfor p,c in PALE: cutline('surroundings',p,c,fl,extra=' data-unreached=\"1\"',mn=14)\nhead=open('drawing.svg')")
# ends that nearly meet
rep("'924,674 889,677","'928,674 889,677"); rep("778,699 725,716 710,722'","778,699 725,716 704,724'"); rep("'932,696 891,700","'938,695 891,700")
rep("'294,1154 283,1194","'310,1118 294,1154 283,1194")
rep("A53='590,750 608","A53='587,751 608"); rep("A27='388,714 372,729 354,745 341,758","A27='388,714 372,729 354,745 343,762")
rep("'627,1265 643,1226","'625,1270 643,1226")
open('scratch/build.py','w').write(s)
