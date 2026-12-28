import math,subprocess
def add(g,s): print(subprocess.run(['./mgpy','svgq.py','add',g,s],capture_output=True,text=True))
def ring(g,cx,cy,start,sgn,total,step=9):
    for i in range(int(total/step)):
        a=math.radians(start+sgn*step*i); c,s=math.cos(a),math.sin(a)
        p=[f'{v:.1f}'.replace('.0','') if v==round(v) else f'{v:.1f}' for v in (cx+20.5*c,cy+20.5*s,cx+55.5*c,cy+55.5*s)]
        yield f'<path id="{g}-tread-{i+1}" class="rm-s-stair" data-layer="stairs" d="M{p[0]},{p[1]} L{p[2]},{p[3]}"/>'
for g,cx,cy,st,sg,t in [('stair-northeast',1216,832,90,-1,270),('stair-southeast',1216,1216,90,-1,270),('stair-southwest',832,1216,0,-1,270),('stair-northwest',832,832,90,1,99)]:
    add(g,'\n'.join(ring(g,cx,cy,st,sg,t)))
q=[(-189,-487,'L'),(189,-487,'A403,403'),(241,-439,'L'),(316,-380,'A59,59'),(338,-338,'A59,59'),(380,-316,'A59,59'),(439,-241,'A59,59')]
d='M785,585'
for r in range(4):
    for x,y,k in q:
        for _ in range(r): x,y=-y,x
        p=f'{1024+x},{1024+y}'
        d+=f' L{p}' if k=='L' else f' {k} 0 0 1 {p}'
d=d.replace('M785,585','M783,585')
# last point equals the start
print(d)
add('hall',f'<path id="tower-outline" class="rm-s-decoration" data-layer="decorations" d="{d} Z"/>')
add('corridor','<circle id="grating" class="rm-s-decoration" data-layer="decorations" cx="1024" cy="1280" r="35"/>')
