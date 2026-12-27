import re
p='out/decor.svg';s=open(p).read()
s=re.sub(r'<path id="stair-entrance-[^\n]*\n','',s)
g='<g id="entrance-corridor" data-name="Entrance Corridor">\n'
ys=list(range(1098,1141,6))+list(range(1158,1177,6))
s=s.replace(g,g+''.join(f'<path id="stair-entrance-{i}" data-layer="stairs" class="rm-s-stair" d="M987.5,{y} L996.5,{y}"/>\n' for i,y in enumerate(ys,1)))
open(p,'w').write(s)
