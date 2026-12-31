import re,subprocess
p="out/decor.svg"; s=open(p).read()
s,n=re.subn(r'<(?:rect|circle) id="platform-(?:nw|se)-(?:balcony|corner)(?:-top)?"[^>]*/>\n?','',s)
assert n==8,n
open(p,"w").write(s)
for a,i,x,y in [("north-west-hall","nw-corner",938,874),("north-west-hall","nw-balcony",896,901),("south-east-hall","se-corner",1174,1110),("south-east-hall","se-balcony",1147,1152)]:
    subprocess.run(["./mgpy","svgq.py","add",a,f'<use id="teleporter-{i}" data-layer="decorations" href="#rm-teleporter-aht-urhgan" x="{x-10}" y="{y-10}" width="20" height="20"/>'],check=True)
