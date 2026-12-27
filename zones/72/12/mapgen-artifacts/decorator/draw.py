import subprocess
def add(a,x): subprocess.run(["./mgpy","svgq.py","add",a,x],check=True)
add("north-west-hall",'<path id="stairs-nw" class="rm-s-stair" data-layer="stairs" d="'+" ".join(f"M886,{y} L906,{y}" for y in range(757,778,5))+'"/>')
add("south-east-hall",'<path id="stairs-se" class="rm-s-stair" data-layer="stairs" d="'+" ".join(f"M{x},1142 L{x},1162" for x in range(1270,1291,5))+'"/>')
for a,i,x,y in [("north-west-hall","nw-balcony",896,901),("north-west-hall","nw-corner",938,874),("south-east-hall","se-balcony",1147,1152),("south-east-hall","se-corner",1174,1109)]:
    add(a,f'<rect id="platform-{i}" class="rm-f-paper rm-s-decoration" data-layer="decorations" x="{x-9}" y="{y-9}" width="18" height="18"/>')
    add(a,f'<circle id="platform-{i}-top" class="rm-s-decoration" data-layer="decorations" cx="{x}" cy="{y}" r="5"/>')
