import re,subprocess
d=open('drawing.svg').read()
S={k:v for k,v in re.findall(r'<path id="(wall-\d+)" class="rm-s-water_edge"[^>]* d="([^"]+)"',d)}
back={'wall-1':'L794,812 L800,798 L802,782 L806,771 L795,764 L787,767 L775,765 L766,770 Z',
'wall-2':'L933,725 L928,738 L926,752 L921,764 L933,771 L940,769 L953,771 L960,764 Z',
'wall-3':'L883,1424 L887,1413 L887,1404 L882,1395 Z'}
area={1:'west-pool-room',4:'middle-tunnel',5:'middle-tunnel',2:'north-pool-room',7:'cavern',8:'cavern',9:'cavern',10:'cavern',6:'cavern-tunnel',11:'cavern-tunnel',12:'south-tunnel',13:'south-tunnel',14:'south-tunnel',15:'south-tunnel',3:'south-chamber',16:'south-chamber',17:'south-chamber'}
assert len(S)==17
for n,a in area.items():
    k=f'wall-{n}'; p=S[k]+(' '+back[k] if k in back else '')
    subprocess.run(['./mgpy','svgq.py','add',a,f'<path id="water.pool-{n}" class="rm-f-pond" data-layer="water" d="{p}"/>'],check=True)
