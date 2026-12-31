import math,subprocess
def arm(cx,cy,deg,r0,r1,w):
    a=math.radians(deg);u=(math.cos(a),math.sin(a));n=(-u[1],u[0])
    p=[(r0,-w),(r1,-w),(r1,w),(r0,w)]
    return "M"+" L".join(f"{round(cx+u[0]*r+n[0]*s)},{round(cy+u[1]*r+n[1]*s)}" for r,s in p)
for side,cx in (("west",896),("east",1152)):
    cy=1322
    for name,deg,r1 in (("nw",210,43),("ne",-30,43),("s",90,44)):
        d=arm(cx,cy,deg,26,r1,5)
        subprocess.run(["./mgpy","svgq.py","add",f"teleporter-{side}",f'<path id="ring-arm-{side}-{name}" data-layer="landmarks" class="rm-f-paper rm-s-building" d="{d} Z"/>'],check=True)
    subprocess.run(["./mgpy","svgq.py","add",f"teleporter-{side}",f'<circle id="ring-inner-{side}" data-layer="landmarks" class="rm-s-building" cx="{cx}" cy="{cy}" r="18"/>'],check=True)
