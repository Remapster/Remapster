# Rewrite group 'waters' in out/drawing.svg: floor-1 from scratch/floor.d, walls from scratch/walls.xml
import re
s=open('out/drawing.svg').read()
d=open('scratch/floor.d').read().strip()
walls=[l for l in open('scratch/walls.xml').read().splitlines() if l.strip()]
n=1000
out=[]
for l in walls:
    n+=1; out.append(l.replace('id="auto"',f'id="wall-{n}"',1))
extra=open('scratch/extra.xml').read().strip() if __import__('os').path.exists('scratch/extra.xml') else ''
body=f'<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" d="{d}"/>\n'+'\n'.join(out)+'\n'+extra+'\n'
s=re.sub(r'(<g id="waters"[^>]*>).*?(</g>)', lambda m:m.group(1)+'\n'+body+m.group(2), s, flags=re.S)
open('out/drawing.svg','w').write(s)
