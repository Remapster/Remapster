import re,subprocess
s=open('drawing.svg').read()
names={'wall-2':('west-hall','nw'),'wall-t8a9b9':('west-hall','ne'),'wall-t3a5c7':('west-hall','sw'),'wall-t85c12':('west-hall','se'),
'wall-4':('east-hall','nw'),'wall-tffa1f':('east-hall','ne'),'wall-te9f47':('east-hall','sw'),'wall-t38719':('east-hall','se')}
def add(a,x):
    r=subprocess.run(['./mgpy','svgq.py','add',a,x],capture_output=True,text=True);print(r.stdout[-200:],r.stderr[-400:])
for i,(a,c) in names.items():
    d=re.search(r'id="%s"[^>]* d="([^"]+)"'%i,s).group(1)
    add(a,f'<path id="basin.{a[:4]}.{c}" data-layer="water" class="rm-f-pond" d="{d}"/>')
for a,x in(('west-hall',(936,946)),('east-hall',(1112,1102))):
    for n,v in zip(('foot','top'),x):
        add(a,f'<path id="warp.{a[:4]}.ramp-{n}" data-layer="landmarks" class="rm-s-decoration" d="M{v},824 L{v},840"/>')
