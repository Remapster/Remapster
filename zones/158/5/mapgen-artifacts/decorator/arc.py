import math,subprocess,json,sys
# heights along an arc of radius 34 px, 0.5 px apart, turn-5, over 80 degrees on the west side
r=34; pts=[]
for i in range(0,96):
    a=math.radians(150+i*0.85); pts.append((1024+r*math.cos(a),1024+r*math.sin(a)))
args=[f"{v:.2f}" for p in pts for v in p]
print(subprocess.run(["./mgpy","measure.py","at",*args,"--trim","turn-5","--json"],capture_output=True,text=True).stdout[:6000])
