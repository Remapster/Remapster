import subprocess
from fit import put,W
def best(b,k):
    return max((put(x/2,y/2,k).distance(W),x/2,y/2) for x in range(2*b[0],2*b[2]) for y in range(2*b[1],2*b[3]))
spots=[('tree.hill-i8-west',(1121,1028,1129,1036),.53,0),('tree.hill-i8-east',(1145,1016,1151,1026),.57,1),
       ('tree.hill-h9-north',(1044,1122,1052,1131),.56,0),('tree.hill-h9-south',(1055,1141,1064,1150),.52,1)]
for i,b,k,m in spots:
    g,x,y=best(b,k); print(i,x,y,k,'wall gap %.1f'%g)
    t=f' transform="translate({2*x:g} 0) scale(-1 1)"' if m else ''
    e=f'<use id="{i}" data-layer="decorations" href="#rm-canopy" x="{x-30*k:.2f}" y="{y-54*k:.2f}" width="{60*k:.2f}" height="{56*k:.2f}"{t}/>'
    subprocess.run(['./mgpy','svgq.py','add','forest-ways',e],check=True)
