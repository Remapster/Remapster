import re
p='out/decor.svg'; s=open(p,encoding='utf-8').read()
for n,x,y in (('west',832,1184),('east',1216,1184),('middle',1024,1056)):
    s,k=re.subn(rf'<circle id="teleporter-{n}-disc"[^>]*/>\n','',s); assert k==1
    new=f'<use id="teleporter-platform-{n}" data-layer="landmarks" href="#rm-teleporter-aht-urhgan" x="{x-10}" y="{y-10}" width="20" height="20"/>'
    s,k=re.subn(rf'<rect id="teleporter-{n}"[^>]*/>',new,s); assert k==1
open(p,'w',encoding='utf-8').write(s)
