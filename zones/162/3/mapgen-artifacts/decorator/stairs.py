import subprocess
o=[]
for i,x in enumerate(range(894,869,-6)): o.append((f"stair-low-{i+1}",f"{x},986 {x},998"))
for i,y in enumerate(range(985,934,-5)): o.append((f"stair-mid-{i+1}",f"858,{y} 870,{y}"))
for i,x in enumerate(range(858,832,-5)): o.append((f"stair-top-{i+1}",f"{x},922 {x},934"))
xml="\n".join(f'<polyline id="{a}" data-layer="stairs" class="rm-s-stair" points="{p}"/>' for a,p in o)
subprocess.run(["./mgpy","svgq.py","add","west-stairs",xml],check=True)
