import math,subprocess
hall=[(887,933,955,831),(961,828,1079,795),(1088,794,1209,812),(1218,814,1337,847),(1346,851,1411,939),(1414,954,1414,1098),(1421,1108,1362,1197),(1348,1216,1236,1267),(1228,1270,1107,1288),(1097,1288,979,1249),(973,1244,907,1139)]
posts=[]
def sq(x,y,ux,uy,r=4.5):
    c=[(1,1),(1,-1),(-1,-1),(-1,1)]
    return "M"+" L".join(f"{x+r*(a*ux-b*uy):.1f},{y+r*(a*uy+b*ux):.1f}" for a,b in c)+" Z"
for a,b,c,d in hall:
    L=math.hypot(c-a,d-b);u=((c-a)/L,(d-b)/L)
    for t in(14,L-14):posts.append(sq(a+u[0]*t,b+u[1]*t,*u))
way=[]
for y in((657,946),(763,959),(866,952),(657,1093),(763,1099),(866,1101)):way.append(sq(*y,1,0))
def add(x):print(subprocess.run(["./mgpy","svgq.py","add","shrine-cave",x],capture_output=True,text=True))
add('<circle id="dark-disc" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="1160" cy="1033" r="98"/>')
add('<circle id="dark-disc-top" data-layer="landmarks" class="rm-s-detail" cx="1160" cy="1033" r="87"/>')
add('<path id="fence-hall" data-layer="decorations" class="rm-s-decoration" d="'+" ".join(f"M{a},{b} L{c},{d}" for a,b,c,d in hall)+'"/>')
add('<path id="fence-hall-posts" data-layer="decorations" class="rm-f-ink_deco" d="'+" ".join(posts)+'"/>')
add('<path id="fence-way" data-layer="decorations" class="rm-s-decoration" d="M640,944 L763,959 L889,951 M640,1092 L763,1099 L889,1101"/>')
add('<path id="fence-way-posts" data-layer="decorations" class="rm-f-ink_deco" d="'+" ".join(way)+'"/>')
