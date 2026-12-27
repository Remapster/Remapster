import math,subprocess
def add(g,s): subprocess.run(['./mgpy','svgq.py','add',g,s],check=True)
C=1018
q=[(-163,-498,186),(163,-498,408),(239,-437,186),(312,-380,54),(338,-338,57),(380,-312,57),(437,-239,54)]
# NE quadrant: points after the big top arc, with the radius of the arc that ends there; turned by quarters
pts=[]
def rot(x,y,k):
    for _ in range(k): x,y=-y,x
    return C+x,C+y
d='M%d,%d'%rot(-239,-437,0)
for k in range(4):
    for i,(x,y,r) in enumerate(q):
        d+=' A%d,%d 0 0 1 %d,%d'%((r,r)+rot(x,y,k))
d+=' Z'
add('twelfth-floor',f'<path id="tower-outline" data-layer="decorations" class="rm-s-decoration" d="{d}"/>')
add('twelfth-floor','<circle id="warp-step" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="827" cy="1221" r="7"/>')
add('twelfth-floor','<circle id="warp-platform" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="811" cy="1237" r="16"/>')
for g,cy,sg in(('north-east-stair',832,1),('south-east-stair',1216,-1)):
    s=''
    n=12
    for i in range(n+1):
        a=math.radians(90*i/n); c,n_=math.cos(a),math.sin(a)
        s+='M%d,%d L%d,%d '%(round(1216-20*c),round(cy+sg*20*n_),round(1216-57*c),round(cy+sg*57*n_))
    add(g,f'<path id="{g}.steps" data-layer="stairs" class="rm-s-stair" d="{s.strip()}"/>')
