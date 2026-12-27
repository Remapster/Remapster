import math,re
p='out/decor.svg'; s=open(p).read()
def hit(P,a,poly):
    dx,dy=math.cos(a),math.sin(a)
    for (x1,y1),(x2,y2) in zip(poly,poly[1:]):
        ex,ey=x2-x1,y2-y1; d=dx*ey-dy*ex
        if abs(d)<1e-9: continue
        t=((x1-P[0])*ey-(y1-P[1])*ex)/d; u=((x1-P[0])*dy-(y1-P[1])*dx)/d
        if t>0 and -1e-6<=u<=1+1e-6: return x1+u*ex,y1+u*ey
def fan(P,poly,a0):
    r=[]
    for k in range(1,6):
        a=math.radians(a0+15*k); x,y=hit(P,a,poly)
        r.append((round(P[0]+6*math.cos(a)),round(P[1]+6*math.sin(a)),round(x),round(y)))
    return r
F={
'hall':[(947,y,973,y) for y in range(848,884,5)],
'turn-hall':fan((947,883),[(973,883),(973,897),(969,905),(960,909),(947,909)],0),
'upper':[(x,883,x,909) for x in range(947,911,-5)],
'middle':[(x,883,x,909) for x in range(880,844,-5)],
'turn-low':fan((845,909),[(819,909),(819,896),(823,887),(832,883),(845,883)],180),
'lower':[(819,y,845,y) for y in range(909,945,5)],
'south':[(819,y,845,y) for y in range(1232,1268,5)],
'turn-south':fan((845,1267),[(845,1293),(832,1293),(823,1289),(819,1280),(819,1267)],90),
'south-top':[(x,1267,x,1293) for x in range(845,881,5)],
}
G={'west-corridors':[], 'east-corridors':[], 'north-hall':[]}
for n,L in F.items():
    for i,(a,b,c,d) in enumerate(L,1):
        for g,side,m in(('west-corridors','w',lambda x:x),('east-corridors','e',lambda x:2048-x)):
            G[g].append(f'<path id="stair-{side}-{n}-{i}" class="rm-s-stair" data-layer="stairs" d="M{m(a)},{b} L{m(c)},{d}"/>')
for i,(x,y) in enumerate([(1002,739),(1046,739),(982,765),(1066,765),(1002,790),(1046,790)],1):
    G['north-hall'].append(f'<circle id="column-{i}" class="rm-f-paper rm-s-decoration" data-layer="decorations" cx="{x}" cy="{y}" r="3"/>')
for g,l in G.items():
    s=re.sub(rf'(<g id="{g}"[^>]*>\n).*?(</g>)',lambda m:m[1]+'\n'.join(l)+'\n'+m[2],s,flags=re.S)
open(p,'w').write(s)
