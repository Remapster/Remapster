import math,subprocess,sys
def add(g,s): 
    r=subprocess.run(['./mgpy','svgq.py','add',g,s],capture_output=True,text=True); print((r.stdout+r.stderr).strip().splitlines()[-1])
# fountains: basin wall and the fainter ring of the game map
for g,x,y,n in [('rosette-north-west',864,992,'nw'),('rosette-north-east',1184,992,'ne'),('rosette-south-west',864,1312,'sw'),('rosette-south-east',1184,1312,'se')]:
    add(g,f'<circle id="fountain-{n}-ring" data-layer="decorations" class="rm-s-slope" cx="{x}" cy="{y}" r="32"/>')
    add(g,f'<circle id="fountain-{n}" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="{x}" cy="{y}" r="17"/>')
W=[((700,856),(700,873)),((695,854),(695,875)),((690,853),(690,876)),((684,852),(687,877)),((678,854),(686,878)),((673,857),(685,879)),((668,861),(684,881)),((664,867),(683,882)),((662,873),(682,884)),((662,879),(682,887)),((662,885),(682,890)),((662,890),(682,893))]
def d(L): return ' '.join(f'M{a[0]},{a[1]} L{b[0]},{b[1]}' for a,b in L)
add('ramp-west',f'<path id="stairs-west" data-layer="stairs" class="rm-s-stair" d="{d(W)}"/>')
add('ramp-east',f'<path id="stairs-east" data-layer="stairs" class="rm-s-stair" d="{d([((2048-a[0],a[1]),(2048-b[0],b[1])) for a,b in W])}"/>')
outer=[(995,1157),(995,1147),(998,1139),(1003,1131),(1011,1126),(1019,1123),(1029,1123),(1037,1126),(1045,1131),(1050,1139),(1053,1147)]
inner=[(1015,1155),(1015,1149),(1019,1145),(1024,1143),(1029,1145),(1033,1149),(1033,1155)]
def hit(P,a):
    dx,dy=math.cos(a),math.sin(a)
    for (x0,y0),(x1,y1) in zip(P,P[1:]):
        ex,ey=x1-x0,y1-y0; den=dx*ey-dy*ex
        if abs(den)<1e-9: continue
        wx,wy=x0-1024,y0-1152
        t=(wx*ey-wy*ex)/den; s=(wx*dy-wy*dx)/den
        if t>0 and -1e-6<=s<=1+1e-6: return round(1024+t*dx),round(1152+t*dy)
S=[(hit(inner,math.radians(a)),hit(outer,math.radians(a))) for a in range(int(sys.argv[1]),344,12)]
add('spiral',f'<path id="stairs-spiral" data-layer="stairs" class="rm-s-stair" d="{d(S)}"/>')
