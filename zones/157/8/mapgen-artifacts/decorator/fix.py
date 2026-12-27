import math,subprocess,re
q=[(241,-439,'E'),(316,-380,'A59,59'),(338,-338,'A59,59'),(380,-316,'A59,59'),(439,-241,'A59,59')]
d='M783,585'
for r in range(4):
    for x,y,k in q:
        for _ in range(r): x,y=-y,x
        if k=='E': k='A257,146' if r%2==0 else 'A146,257'
        d+=f' {k} 0 0 1 {1024+x},{1024+y}'
d+=' Z'
print(subprocess.run(['./mgpy','svgq.py','rm','tower-outline'],capture_output=True,text=True))
def add(g,s): print(subprocess.run(['./mgpy','svgq.py','add',g,s],capture_output=True,text=True).returncode)
add('hall',f'<path id="tower-outline" class="rm-s-decoration" data-layer="decorations" d="{d}"/>')
s=''
for i in range(11,16):
    a=math.radians(90+9*i);c,n=math.cos(a),math.sin(a)
    s+=f'<path id="stair-northwest-tread-{i+1}" class="rm-s-stair" data-layer="stairs" d="M{832+20.5*c:.1f},{832+20.5*n:.1f} L{832+55.5*c:.1f},{832+55.5*n:.1f}"/>\n'
add('stair-northwest',s)
