s=open('scratch/draw.py').read()
s=s.replace("def M(a,i,s,f=I): L(a,i,[f(p) for p in P(s)])","""fb=[4,2,30]  # last floor, hidden wall and ledge number used
def bridge(a,f,box,edge,h1,h2):
    x0,y0,x1,y1=box
    fb[0]+=1; put(a,'<path id="floor-%d" data-layer="floor-L1" class="rm-f-floor_built" d="%s"/>'%(fb[0],d([f(p) for p in [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]],1)))
    fb[2]+=1; put(a,'<path id="ledge-%d" data-layer="walls" class="rm-s-wall_built" d="%s"/>'%(fb[2],d([f(p) for p in P(edge)])))
    for h in (h1,h2):
        fb[1]+=1; put(a,'<path id="wall-%d" data-layer="walls-hidden" class="rm-s-wall" d="%s"/>'%(fb[1],d([f(p) for p in P(h)])))
def M(a,i,s,f=I):
    pts=P(s)
    if s not in (cornA,cornB): return L(a,i,[f(p) for p in pts])
    A=s==cornA
    k=1 if A else 0
    # the corner's edge between its two footbridges keeps the id; the short ends past a bridge are lines of their own
    ends=[pts[0:2],pts[-2:]]
    L(a,i,[f(p) for p in pts[2:-2]])
    for e in ends:
        fb[2]+=1; L(a,'ledge-%d'%fb[2],[f(p) for p in e])
    if A:
        bridge(a,f,(727,937,731,950),'731,948 731,941','731,941 727,941','731,948 727,948')
        bridge(a,f,(748,921,761,925),'750,925 757,925','750,925 750,921','757,925 757,921')
    else:
        bridge(a,f,(778,919,791,924),'781,924 787,924','781,924 781,919','787,924 787,919')
        bridge(a,f,(803,940,807,953),'803,942 803,949','803,942 807,942','803,949 807,949')""")
s=s.replace("fl='<path id","""trees=[(759,1024,4,2),(771,961,3,1),(902,1091,3,1),(1013,1154,3,1),(1089,1143,3,1),(1223,1018,3,1),(1201,1061,3,1)]
T=[[(x-b,y-r),(x+b,y-r),(x+r,y-b),(x+r,y+b),(x+b,y+r),(x-b,y+r),(x-r,y+b),(x-r,y-b)] for x,y,r,b in trees]
for n0,t in enumerate(T): put([w,w,m,m,m,e,e][n0],W%('wall-%d'%(101+n0),d(t,1)))
fl='<path id""",1)
s=s.replace("+' '+d(i2[:-1],1))","+' '+d(i2[:-1],1)+''.join(' '+d(t,1) for t in T))")
s=s.replace("""fl%('context','rm-f-floor_field',""","""fl%('context','rm-f-floor_field" data-covered="yes',""")
open('scratch/draw.py','w').write(s)
