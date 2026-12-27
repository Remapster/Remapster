import subprocess
def add(area,xml):
    r=subprocess.run(['./mgpy','svgq.py','add',area,xml],capture_output=True,text=True)
    if r.returncode: print(area,r.stdout,r.stderr)
def path(id,layer,cls,d): return f'<path id="{id}" data-layer="{layer}" class="{cls}" d="{d}"/>'
# ladders: rails along (ux,uy), rungs across
def ladder(area,id,cx,cy,u,L,w):
    ux,uy=u; vx,vy=-uy,ux
    p=lambda a,b:f'{cx+a*ux+b*vx:g},{cy+a*uy+b*vy:g}'
    d=' '.join(f'M{p(-L,s*w)} L{p(L,s*w)}' for s in(-1,1))
    r=(L*2)/3
    d+=' '+' '.join(f'M{p(a,-w)} L{p(a,w)}' for a in(-r,0,r))
    add(area,path(id,'decorations','rm-s-decoration',d))
A=(1,-1);B=(1,1)
for area,id,x,y,u in [('pit-hall-north','ladder-1',888.5,774.5,A),('pit-hall-east','ladder-2',1158.5,775.5,B),('west-hall-south','ladder-3',390.5,1159.5,B),('north-east-hall','ladder-4',1414.5,632.5,A),('pit-hall-south','ladder-5',889.5,1272.5,B),('south-east-hall','ladder-6',1414.5,1272.5,A)]:
    ladder(area,id,x,y,u,6,2.5)
for area,id,x in [('upper-room-west','ladder-7',438),('gate-room-west','ladder-8',586),('sewer-east','ladder-9',1718)]:
    ladder(area,id,x,1024,(1,0),7.5,3)
# short flights with their low side walls
for area,n,xs,a,b in [('upper-room-west',1,(403,407,411),402,416),('gate-room-west',2,(613,617,621),608,622),('sewer-east',3,(1683,1687,1691),1682,1696)]:
    for i,x in enumerate(xs,1): add(area,path(f'stair-{n}-{i}','stairs','rm-s-stair',f'M{x},1012 L{x},1036'))
    add(area,path(f'stair-side-{n}','decorations','rm-s-decoration',f'M{a},1011 L{b},1011 M{a},1037 L{b},1037'))
# bridge parapets run on past the pits
for area,y0,y1,y2,y3 in [('pit-hall-north',775,793,871,889),('pit-hall-south',1159,1177,1255,1273)]:
    add(area,path('parapet-'+area,'decorations','rm-s-decoration',' '.join(f'M{x},{a} L{x},{b}' for x in(755,781) for a,b in((y0,y1),(y2,y3)))))
add('pit-hall-east',path('parapet-pit-hall-east','decorations','rm-s-decoration',' '.join(f'M{a},{y} L{b},{y}' for y in(883,909) for a,b in((1159,1177),(1255,1273)))))
