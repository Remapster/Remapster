import math,subprocess
def add(g,els): subprocess.run(["./mgpy","svgq.py","add",g,"".join(els)],check=True,stdout=subprocess.DEVNULL)
L='<path id="%s" class="rm-s-stair" data-layer="stairs" d="M%g,%g L%g,%g"/>'
els=[]
for i in range(1,36):
    a=math.radians(i*7.5); p=lambda r:(round(1024-r*math.cos(a),1),round(1088+r*math.sin(a),1))
    els.append(L%(("stairs.spiral-%d"%i,)+p(20)+p(56)))
for e in els: add("spiral-room",[e])
for i,x in enumerate((1100,1104,1108,1112),1): add("north-round-room",[L%("stairs.platform-north-%d"%i,x,889,x,903)])
for i,x in enumerate((948,944,940,936),1): add("south-round-room",[L%("stairs.platform-south-%d"%i,x,1273,x,1287)])
