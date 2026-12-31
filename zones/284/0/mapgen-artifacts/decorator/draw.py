import math,re
def P(pts): return 'M'+' L'.join(f'{round(x)},{round(y)}' for x,y in pts)
o=[]
for k in range(4):
    c=391+8.5*k
    a,b=[((s+c)/2,(s-c)/2) for s in (1909,2120)]
    o.append(f'<path id="entrance-step-{k+1}" data-layer="stairs" class="rm-s-stair" d="{P([a,b])}"/>')
for k in range(6):
    t=math.radians(15+60*k); r=(math.sin(t),-math.cos(t)); u=(math.cos(t),math.sin(t))
    cx,cy=988+162*r[0],1028+162*r[1]
    q=[(cx+44*i*u[0]+21.5*j*r[0],cy+44*i*u[1]+21.5*j*r[1]) for i,j in((-1,1),(1,1),(1,-1),(-1,-1))]
    o.append(f'<path id="reading-table-{k+1}" data-layer="landmarks" class="rm-f-paper rm-s-decoration" d="{P(q)} Z"/>')
    o.append(f'<circle id="table-lamp-{k+1}" data-layer="landmarks" class="rm-s-decoration" cx="{round(cx)}" cy="{round(cy)}" r="5"/>')
for n,(x,y) in enumerate(((1248,685),(1330,766)),1):
    o.append(f'<path id="flower-stand-{n}" data-layer="decorations" class="rm-f-paper rm-s-decoration" d="{P([(x,y-15),(x+15,y),(x,y+15),(x-15,y)])} Z"/>')
    o.append(f'<circle id="flowers-{n}" data-layer="decorations" class="rm-f-vegetation rm-s-decoration" cx="{x}" cy="{y}" r="5"/>')
c=['<path id="counter" data-layer="landmarks" class="rm-f-paper" d="M1258,868 L1282,861 L1327,1028 L1301,1035 L1303,1028 Z"/>',
   '<path id="counter-edge" data-layer="landmarks" class="rm-s-decoration" d="M1282,859 L1328,1029"/>']
s=open('out/decor.svg').read()
for g,els in(('counter-room',c),('hall',o)):
    s=re.sub(rf'(<g id="{g}"[^>]*>)[\s\S]*?</g>',lambda m:m[1]+'\n'+'\n'.join(els)+'\n</g>',s)
open('out/decor.svg','w').write(s)
