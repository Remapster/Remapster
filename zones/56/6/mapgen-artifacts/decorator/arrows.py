import re,math
D=open('drawing.svg').read();S=open('out/decor.svg').read()
def subs(d):
    r=[]
    for m in re.finditer(r'M([^MZ]*)(Z?)',d):
        p=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',m[1])]
        if m[2]:p.append(p[0])
        r.append(p)
    return r
walls=[(i,p) for i,d in re.findall(r'<path id="(wall-[\w]+)"[^>]*? d="([^"]*)"',D) for p in subs(d)]
wat=[('w',p) for d in re.findall(r'<path id="water[^>]*? d="([^"]*)"',S) for p in subs(d)]
def pts(ps):
    o=[]
    for i,p in ps:
        for a,b in zip(p,p[1:]):
            n=max(1,int(math.dist(a,b)))
            o+=[(i,a[0]+(b[0]-a[0])*k/n,a[1]+(b[1]-a[1])*k/n) for k in range(n+1)]
    return o
W=pts(walls);A=pts(wat)
banks={'north-east':((890,950),(888,960),['wall-42','wall-43']),'north-west':((848,905),(965,1025),['wall-48','wall-49']),
'south-east':((1028,1088),(968,1032),['wall-44','wall-45']),'south-west':((960,1022),(1014,1076),['wall-46','wall-47'])}
for n,(xr,yr,led) in banks.items():
    best=[]
    for L in led:
        for X,Y in {(round(x),round(y)) for i,x,y in W if i==L and xr[0]<=x<=xr[1] and yr[0]<=y<=yr[1]}:
            near=[q for q in W+A if math.dist((X,Y),q[1:])<95]
            for a in range(-180,180,10):
                c,s=math.cos(math.radians(a)),math.sin(math.radians(a))
                cl=99;cross=0;clH=99
                for i,x,y in near:
                    u=(x-X)*c+(y-Y)*s;v=-(x-X)*s+(y-Y)*c
                    # head box u36..60, shaft -36..36 (half width 3, head half width 11)
                    dh=math.hypot(max(36-u,0,u-60),max(abs(v)-11,0))
                    ds=math.hypot(max(-36-u,0,u-36),max(abs(v)-3,0))
                    if i==L and abs(u)<13 and abs(v)<14: cross=1;continue
                    cl=min(cl,dh,ds)
                if cross and cl>0: best.append((round(cl,1),L,X,Y,a))
    best.sort(reverse=True);print(n);[print('  ',b) for b in best[:14]]
