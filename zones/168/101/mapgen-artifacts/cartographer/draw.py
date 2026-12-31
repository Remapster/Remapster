import re
from pathlib import Path
M=lambda pts:[(2048-x,y) for x,y in pts]
A=[]  # area, layer, class, id, pts, attrs
def d(pts,z=False): return "M"+" L".join(f"{x},{y}" for x,y in pts)+(" Z" if z else "")
# west half, everything mirrored on x 1024
plat=[(914,564),(917,552),(909,535),(914,515),(927,494),(938,484),(953,482),(962,462),(973,426),(991,411),(1024,405)]
edge=[(914,564),(934,578),(955,592),(980,601),(1024,607)]
north=[(914,564),(897,562),(892,592),(897,602),(890,612),(864,640),(863,656),(855,667)]
nw=[(855,667),(844,670),(843,681),(821,709)]
west=[(821,709),(834,711),(840,722),(840,734),(833,745),(821,747),(821,790),(836,806),(857,803),(879,818)]
para=[(879,818),(896,815),(913,824),(928,842),(935,860),(933,872)]
sw=[(933,872),(941,879),(949,897),(946,916),(959,924),(969,950)]
c1=[(879,818),(866,828),(857,841),(812,862),(775,892),(740,926),(707,947),(704,987),(719,1002)]
gr=[(719,1002),(749,1033)]
c2=[(749,1033),(765,1048),(804,1048),(825,1012),(861,979),(891,941),(911,895),(924,889),(933,872)]
pitw=[(969,950),(958,970),(950,992),(949,1028),(955,1053),(984,1053)]
pite=[(969,950),(984,950)]
ramp=[(992,889),(985,896),(984,950),(984,1053)]
gate=[(984,1053),(1000,1062),(1000,1086),(989,1088)]
corr=[(989,1088),(989,1413)]
h1=[(989,1413),(942,1440)]
p1=[(942,1440),(949,1460),(962,1474),(967,1486),(960,1493),(946,1492),(912,1488)]
h2=[(912,1488),(912,1553),(942,1605),(994,1635)]
p2=[(994,1635),(1009,1619),(1015,1599),(1024,1589)]
U=' data-unreached="1"'
W=[("arena",plat,"wall-t428d7","wall-t46b4f",U),("arena",north,"wall-t49212","wall-t66a54",""),("arena",nw,"wall-te7154","wall-t7b418",""),
("arena",west,"wall-tdd791","wall-te90e4",""),("arena",para,"ledge-1","ledge-2",""),("arena",sw,"wall-t9c7c1","wall-t2809c",""),
("side-chambers",c1,"wall-t78faf","wall-t4d3a5",U),("side-chambers",gr,"wall-1","wall-2",U),("side-chambers",c2,"wall-t828fd","wall-td7f9e",U),
("ramp",pitw,"wall-tf0cdc","wall-t3812f",""),("ramp",pite,"ledge-3","ledge-4",""),("ramp",ramp,"ledge-5","ledge-6",""),
("ramp",gate,"wall-t4fc9c","wall-3",""),
("corridor",corr,"wall-t6ec66","wall-t93f52",""),("round-hall",h1,"wall-te9a16","wall-t312a5",""),("round-hall",p1,"wall-ta1692","wall-t4090d",""),
("round-hall",h2,"wall-taf942","wall-taeb5e","")]
out={k:[] for k in("arena","side-chambers","ramp","corridor","round-hall")}
def el(a,i,cls,layer,pts,z=False,x=""): out[a].append(f'<path id="{i}" class="{cls}" data-layer="{layer}"{x} d="{d(pts,z)}"/>')
F="rm-f-floor_field"
def chain(*s):
    r=[]
    for q in s:
        for p in q:
            if not r or r[-1]!=p: r.append(p)
    return r
def sym(half): return half+[p for p in M(half)[::-1] if p!=half[-1] and p!=half[0]]
el("arena","floor-1",F,"floor-L0",sym(edge),False) if 0 else None
el("arena","floor-2",F,"floor-L0",chain(plat,M(plat)[::-1],M(edge),edge[::-1])[:-1],True,U)
arenah=chain(edge[::-1],north,nw,west,para,sw,)  # from 1024,607 down to 969,950
el("arena","floor-1",F,"floor-L0",chain(arenah,M(arenah)[::-1])[:-1],True)
ch=chain(c1,gr,c2,para[::-1])[:-1]
el("side-chambers","floor-3",F,"floor-L0",ch,True,U); el("side-chambers","floor-4",F,"floor-L0",M(ch),True,U)
el("ramp","floor-5",F,"floor-L0",chain(pitw,M(pitw)[::-1]),True)
el("ramp","floor-6",F,"floor-L1",[(984,950),(984,1053),(1000,1062),(1000,1072),(1048,1072),(1048,1062),(1064,1053),(1064,950)],True)
c=[(1000,1072),(1000,1086),(989,1088),(989,1413)]
el("corridor","floor-7",F,"floor-L0",c+M(c)[::-1],True)
hh=chain(h1,p1,h2,p2); el("round-hall","floor-8",F,"floor-L0",chain(hh,M(hh)[::-1]),True)
for a,p,i,j,x in W:
    if i=="wall-t428d7":
        el(a,i,"rm-s-wall","walls",chain(p,M(p)[::-1]),x=x); continue
    k="rm-s-wall_built" if a in("corridor","round-hall") or p is gate else "rm-s-wall"
    if p is p2: continue
    el(a,i,k,"walls",p,x=x); el(a,j,k,"walls",M(p),x=x)
el("arena","ledge-t3d0b5","rm-s-wall","walls",chain(edge,M(edge)[::-1]))
el("round-hall","wall-t05f74","rm-s-wall_built","walls",chain(p2,M(p2)[::-1]))
el("ramp","wall-t806dc","rm-s-wall","walls-hidden",[(984,950),(1064,950)])
el("ramp","wall-4","rm-s-wall","walls-hidden",[(984,1053),(1064,1053)])
names={"arena":"Arena","side-chambers":"Side chambers","ramp":"Ramp and pit","corridor":"Corridor","round-hall":"Round hall"}
g="".join(f'<g id="{k}" data-name="{names[k]}">\n'+"\n".join(v)+"\n</g>\n" for k,v in out.items())
f=Path("out/drawing.svg"); s=f.read_text(); s=s[:s.index("</defs>")+7]+"\n"+g+"</svg>\n"; f.write_text(s)
