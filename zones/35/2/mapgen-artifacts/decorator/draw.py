import math,subprocess,sys
def add(a,x): 
    r=subprocess.run(['./mgpy','svgq.py','add',a,x],capture_output=True,text=True)
    print((r.stdout+r.stderr).strip()[-160:])
def dev(a,i,x,y,out):
    d=''
    for k in (0,120,240):
        t=math.radians(out+k); c,s=math.cos(t),math.sin(t)
        d+=f'M{round(x+6*c)},{round(y+6*s)} L{round(x+12*c)},{round(y+12*s)} '
    add(a,f'<path id="{i}-legs" data-layer="landmarks" class="rm-s-decoration" d="{d.strip()}"/>')
    add(a,f'<circle id="{i}" data-layer="landmarks" class="rm-f-paper rm-s-decoration" cx="{x}" cy="{y}" r="6"/>')
dev('main-building','central-machine',1024,1088,270)
for a,cx,cy,v in (('north-tower',1024,576,0),('west-tower',512,960,1),('east-tower',1536,960,1),('southwest-tower',768,1536,0),('southeast-tower',1280,1536,0)):
    if v: dev(a,a+'-machine-n',cx,cy-134,270); dev(a,a+'-machine-s',cx,cy+134,90)
    else: dev(a,a+'-machine-w',cx-134,cy,180); dev(a,a+'-machine-e',cx+134,cy,0)
for n,(x,y) in enumerate(((1010,1013),(1038,1013),(1010,1035),(1038,1035)),1):
    add('main-building',f'<ellipse id="hall-column-{n}" data-layer="decorations" class="rm-f-paper rm-s-decoration" cx="{x}" cy="{y}" rx="4" ry="3"/>')
# stencil at 0.38: tip 104 -> 39.5, middle line y 21 -> 8; tip 12 px past the edge
S=.38
for n,(x,y,r) in enumerate(((1229,1088,0),(1229,1152,0),(819,1088,180),(819,1152,180),(960,1293,90),(1088,1293,90)),1):
    add('main-building',f'<use id="drop-{n}" data-layer="decorations" href="#rm-one-way" x="{x-27.5:g}" y="{y-8:g}" width="{112*S:.1f}" height="{40*S:.1f}" transform="rotate({r} {x} {y})"/>')
