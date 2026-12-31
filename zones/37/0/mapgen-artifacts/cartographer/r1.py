s=open("scratch/draw.py").read()
i=s.index("# the two shafts"); j=s.index('body="".join')
new='''# the two shafts: one drawing, 320 px apart (T-07); supports close the rim (F001)
U=' data-unreached="1"'
def w2(a,i,pts,z=False,u=False): add(a,f'<path id="{i}" class="rm-s-wall_built" data-layer="walls"{U if u else ""} d="{P(pts,z)}"/>')
for a,d,n,tw in (("west-shaft",0,6,"wall-t5264b"),("east-shaft",320,8,"wall-1")):
    s=lambda pts:[(x+d,y) for x,y in pts]
    m=lambda pts:[(1728-x+d,y) for x,y in pts]
    k=d//320; c=864+d; fn=10+4*k; wn=8+10*k; pw=2+3*k
    pit=(P(s([(847,1338),(827,1349),(804,1388),(841,1451),(887,1451),(924,1388),(901,1349),(881,1338),(881,1368)]))
         +f" A32,32 0 1 1 {c-17},1368 Z")
    way=f"M{c-17},1320 L{c+17},1320 L{c+17},1368 A32,32 0 1 1 {c-17},1368 Z"
    L=[(852,1204),(827,1204),(827,1322),(813,1322),(796,1351)]
    inn=[(818,1364),(827,1349),(847,1338)]
    floor(a,f"floor-{n}",s(L+inn)+m((L+inn)[::-1]))
    side=[(790,1360),(774,1388),(797,1428),(820,1415),(804,1388),(813,1373)]
    low=[(803,1438),(826,1478),(858,1478),(858,1451),(841,1451),(826,1425)]
    for q,pts in enumerate((s(side),m(side),s(low),m(low))): floor(a,f"floor-{fn+q}",pts)
    add(a,f'<path id="floor-{n+1}" class="rm-f-floor_built" data-layer="floor-L1" d="{way}"/>')
    w2(a,tw,s(L)); w2(a,f"wall-{wn}",m(L))
    for q,(g,pts) in enumerate(((s,side[:3]),(m,side[:3]),(s,low[:3]),(m,low[:3]))): w2(a,f"wall-{wn+1+q}",g(pts),u=True)
    up=[(796,1351),(790,1360),(813,1373),(818,1364)]
    lo=[(797,1428),(803,1438),(826,1425),(820,1415)]
    w2(a,f"wall-{wn+5}",s(up),True); w2(a,f"wall-{wn+6}",m(up),True)
    w2(a,f"wall-{wn+7}",s(lo),True,True); w2(a,f"wall-{wn+8}",m(lo),True,True)
    w2(a,f"wall-{wn+9}",s([(858,1478),(870,1478),(870,1451),(858,1451)]),True,True)
    add(a,f'<path id="wall-{pw}" class="rm-s-wall_built" data-layer="walls" data-pit="1" d="{pit}"/>')
    w2(a,f"wall-{pw+1}",s([(847,1280),(847,1338)])); w2(a,f"wall-{pw+2}",s([(881,1280),(881,1338)]))
'''
open("scratch/draw.py","w").write(s[:i]+new+s[j:])
