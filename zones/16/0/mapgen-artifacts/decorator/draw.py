import math,subprocess
R=[(1461,994),(1464,989),(1482,990),(1484,978),(1519,978),(1520,992),(1530,1007),(1548,1009),(1564,1002),(1566,985),(1551,970),(1530,970),(1517,958),(1513,940),(1521,929),(1518,911),(1502,909),(1508,895),(1494,888),(1489,869),(1470,860),(1452,853),(1450,836),(1463,815),(1464,794),(1454,783)]
L=[(2880-x,y) for x,y in reversed(R)]
d="M"+" L".join(f"{x},{y}" for x,y in R+L)
def poly(r,n,o=0): return "M"+" L".join(f"{round(1440+r*math.sin(math.radians(o+360/n*i)))},{round(928-r*math.cos(math.radians(o+360/n*i)))}" for i in range(n))+"Z"
A="south-east-island"
def add(a,x): print(subprocess.run(["./mgpy","svgq.py","add",a,x],capture_output=True,text=True))
add(A,f'<path id="spire-platform" data-layer="landmarks" class="rm-f-paper rm-s-decoration" d="{d}"/>')
add(A,f'<path id="spire-outer" data-layer="landmarks" class="rm-f-paper rm-s-building" d="{poly(63,16)}"/>')
add(A,f'<path id="spire-tower" data-layer="landmarks" class="rm-f-paper rm-s-building" d="{poly(38,8,22.5)}"/>')
add(A,f'<path id="spire-core" data-layer="landmarks" class="rm-f-paper rm-s-building" d="{poly(21,8,22.5)}"/>')
for a,n,x,y in (("west-island","west",416,768),("south-west-island","south-west",1056,1280),(A,"south-east",1376,1280)):
  add(a,f'<path id="gate-end-{n}-arms" data-layer="decorations" class="rm-s-decoration" d="M{x-7},{y-7} L{x+7},{y+7} M{x+7},{y-7} L{x-7},{y+7}"/>')
  add(a,f'<circle id="gate-end-{n}" data-layer="decorations" class="rm-f-paper rm-s-decoration" cx="{x}" cy="{y}" r="5"/>')
