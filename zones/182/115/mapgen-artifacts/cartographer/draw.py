import re,math
def arc(cx,cy,a0,a1,r=77,step=10):
    n=round(abs(a1-a0)/step)
    return [(round(cx+r*math.cos(math.radians(a0+(a1-a0)*i/n))),round(cy+r*math.sin(math.radians(a0+(a1-a0)*i/n)))) for i in range(n+1)]
B,N='rm-s-wall_built','rm-s-wall'
brE=[(643,697),(646,710),(655,722),(671,726),(684,738),(701,749)]
brI=[(1181,1075),(1170,1086),(1154,1089),(1138,1101),(1138,1114),(1130,1133)]
eH7=[(1027,874),(1042,875),(1053,884)]; eK5=[(1414,595),(1413,611),(1404,621)]
eI12=[(1121,1491),(1122,1509),(1117,1517)]; eG13=[(925,1622),(908,1620),(899,1612)]
E5=[(643,697)]+arc(720,672,180,360)
F8a=arc(848,1056,270,360); F8b=arc(848,1056,90,180)
J5a=arc(1232,672,180,270); J5b=arc(1232,672,0,90)
A=[
('hall-e5','Hall at E-5',E5+[(797,749)]+brE[::-1][:-1],
  [(B,E5+[(797,749)]),(N,brE),(B,[(701,749),(771,749)])]),
('walkway-f7','Walkway at F-7',[(771,749),(797,749),(797,979),(771,979)],
  [(B,[(771,749),(771,979)]),(B,[(797,749),(797,979)])]),
('hall-f8','Hall at F-8',[(771,979)]+F8a+[(925,1133)]+F8b,
  [(B,[(797,979)]+F8a+[(925,1133)]),(B,[(899,1133)]+F8b+[(771,979)])]),
('walkway-g10','Walkway at G-10',[(899,1133),(925,1133),(925,1363),(899,1363)],
  [(B,[(899,1133),(899,1363)]),(B,[(925,1133),(925,1363)])]),
('hall-h11','Hall at H-11',[(899,1363),(1053,1363),(1053,1517),(899,1517)],
  [(B,[(899,1363),(899,1517)]),(B,[(925,1363),(1027,1363)]),(B,[(1053,1363),(1053,1491)]),(B,[(925,1517),(1053,1517)])]),
('walkway-g13','Walkway at G-13',[(899,1517),(925,1517)]+eG13,
  [(B,[(925,1517)]+eG13+[(899,1517)])]),
('walkway-i12','Walkway at I-12',[(1053,1491)]+eI12+[(1053,1517)],
  [(B,[(1053,1491)]+eI12+[(1053,1517)])]),
('walkway-h10','Walkway at H-10',[(1027,1133),(1053,1133),(1053,1363),(1027,1363)],
  [(B,[(1027,1133),(1027,1363)]),(B,[(1053,1133),(1053,1363)])]),
('hall-i8','Hall at I-8',[(1027,979),(1181,979)]+brI+[(1027,1133)],
  [(B,[(1027,979),(1027,1133)]),(B,[(1053,979),(1155,979)]),(B,[(1181,979),(1181,1075)]),(N,brI),(B,[(1130,1133),(1053,1133)])]),
('walkway-h7','Walkway at H-7',eH7+[(1053,979),(1027,979)],
  [(B,[(1027,979)]+eH7+[(1053,979)])]),
('walkway-i7','Walkway at I-7',[(1155,749),(1181,749),(1181,979),(1155,979)],
  [(B,[(1155,749),(1155,979)]),(B,[(1181,749),(1181,979)])]),
('hall-j5','Hall at J-5',[(1155,749)]+J5a+[(1309,595)]+J5b,
  [(B,[(1155,749)]+J5a+[(1309,595)]),(B,[(1309,621)]+J5b+[(1181,749)])]),
('walkway-k5','Walkway at K-5',[(1309,595)]+eK5+[(1309,621)],
  [(B,[(1309,595)]+eK5+[(1309,621)])]),
]
earth={}
W={
'hall-e5':[(B,E5+[(797,979)]),(N,brE),(B,[(701,749),(771,749)])],
'walkway-f7':[(B,[(771,749)]+F8b[::-1]+[(899,1133)])],
'hall-f8':[(B,[(797,979)]+F8a+[(925,1363)])],
'walkway-g13':[(B,[(925,1517)]+eG13+[(899,1133)])],
'hall-h11':[(B,[(925,1363),(1027,1363)])],
'walkway-i12':[(B,[(1053,1491)]+eI12+[(925,1517)])],
'walkway-h10':[(B,[(1053,1133),(1053,1491)])],
'hall-i8':[(B,[(1053,1133),(1130,1133)]),(N,brI),(B,[(1053,979),(1155,979)])],
'walkway-i7':[(B,[(1181,749),(1181,1075)])],
'walkway-h7':[(B,[(1027,1363)]+eH7+[(1053,979)])],
'walkway-k5':[(B,[(1155,979)]+J5a+eK5+[(1309,621)])],
'hall-j5':[(B,[(1309,621)]+J5b+[(1181,749)])],
}
A=[(i,n,f,W.get(i,[])) for i,n,f,_ in A]
# traced ids
T=[]
for m in re.finditer(r'<(?:path|polyline|line|polygon)\b[^>]*>',open('walls.svg').read()):
    s=m[0]; i=re.search(r'\bid="(wall-t[^"]+)"',s); d=re.search(r'\bd="([^"]*)"|points="([^"]*)"',s)
    if i and d:
        v=list(map(float,re.findall(r'-?\d+\.?\d*',d[1] or d[2]))); T.append((i[1],list(zip(v[::2],v[1::2]))))
def seg(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1];L=dx*dx+dy*dy or 1
    t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/L));return math.hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy)
def samp(P):
    for a,b in zip(P,P[1:]):
        n=max(1,int(math.dist(a,b)/3))
        for k in range(n): yield (a[0]+(b[0]-a[0])*k/n,a[1]+(b[1]-a[1])*k/n)
used=set()
def tid(P):
    best=(12,None)
    for i,t in T:
        if i in used: continue
        s=sum(3 for q in samp(t) if min(seg(q,a,b) for a,b in zip(P,P[1:]))<2.5)
        if s>best[0]: best=(s,i)
    if best[1]: used.add(best[1])
    return best[1]
ds=lambda P,z='':'M'+' L'.join(f'{x} {y}' for x,y in P)+z
o='';n=0;f=0
for id,name,fl,ws in A:
    f+=1
    o+=f'<g id="{id}" data-name="{name}">\n<path id="floor-{f}" class="rm-f-floor_built" data-layer="floor-L0" d="{ds(fl,"Z")}"/>\n'
    if id in earth: f+=1;o+=f'<path id="floor-{f}" class="rm-f-floor_field" data-layer="floor-L0" d="{ds(earth[id],"Z")}"/>\n'
    for c,P in ws:
        i=tid(P)
        if not i: n+=1;i=f'wall-{n}'
        o+=f'<path id="{i}" class="{c}" data-layer="walls" d="{ds(P)}"/>\n'
    o+='</g>\n'
s=open('out/drawing.svg').read()
s=s[:s.index('</defs>')+7]+'\n'+o+'</svg>\n'
open('out/drawing.svg','w').write(s)
print(n,'without a traced id')
