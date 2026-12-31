import math,subprocess,sys
def rot(p,a,cx,cy):
    x,y=p[0],p[1];s,c=math.sin(a),math.cos(a)
    return f"{round(cx+x*c-y*s)},{round(cy+x*s+y*c)}"
for area,cx in(("west-tower",864),("east-tower",1184)):
    cy=1236; t=area.split('-')[0]
    out=[f'<circle id="{t}.ring" data-layer="decorations" class="rm-s-detail" cx="{cx}" cy="{cy}" r="24"/>']
    for n,d in(("s",0),("nw",120),("ne",-120)):
        q=lambda x,y:rot((x,y),math.radians(d),cx,cy)
        out.append(f'<path id="{t}.beam-{n}" data-layer="landmarks" class="rm-f-paper rm-s-decoration" d="M{q(-4,82)} L{q(-4,47)} L{q(4,47)} L{q(4,82)}"/>')
        out.append(f'<path id="{t}.pylon-{n}" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M{q(-7,33)} L{q(7,33)} L{q(7,40)} L{q(4,47)} L{q(-4,47)} L{q(-7,40)} Z"/>')
    for e in out:
        r=subprocess.run(["./mgpy","svgq.py","add",area,e],capture_output=True,text=True)
        print(r.stdout[-200:],r.stderr[-300:])
