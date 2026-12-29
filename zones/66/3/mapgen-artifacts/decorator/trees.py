import subprocess
T=[("north-court",830,912),("north-court",963,959),("north-court",1023,1018),("north-court",1035,849),("north-court",1090,956),("south-court",891,1170),("south-court",929,1153)]
for i,(a,x,y) in enumerate(T,1):
    subprocess.run(["./mgpy","svgq.py","add",a,f'<use id="tree-{i}" data-layer="decorations" href="#rm-conifer" x="{x-14.4:g}" y="{y-48.6:g}" width="28.8" height="50.4"/>'],check=True)
