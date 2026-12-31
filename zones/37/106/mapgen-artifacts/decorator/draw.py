import math,subprocess
def add(g,s): print(subprocess.run(['./mgpy','svgq.py','add',g,s],capture_output=True,text=True))
def pt(cx,a,t,w):
    c,s=math.cos(math.radians(a)),math.sin(math.radians(a))
    return f"{round(cx+c*t-s*w)},{round(1231+s*t+c*w)}"
for side,cx,cols in (('west',864,[(920,856),(840,936)]),('east',1184,[(1128,856),(1208,936)])):
    t=side+'-teleporter'
    for n,a,e in (('nw',210,54),('ne',330,54),('s',90,56)):
        p=lambda d,w:pt(cx,a,d,w)
        add(t,f'<path id="{side}-arm-{n}" data-layer="landmarks" class="rm-f-paper rm-s-decoration" d="M{p(43,-3)} L{p(e,-3)} L{p(e,3)} L{p(43,3)} Z"/>')
        add(t,f'<path id="{side}-post-{n}" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M{p(32,-6)} L{p(39,-5)} L{p(45,0)} L{p(39,5)} L{p(32,6)} Z"/>')
    add(t,f'<circle id="{side}-ring" data-layer="landmarks" class="rm-s-decoration" cx="{cx}" cy="1231" r="24"/>')
    for i,(x,y) in enumerate(cols,1):
        add(side+'-hall',f'<circle id="{side}-column-{i}" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="{x}" cy="{y}" r="6"/>')
