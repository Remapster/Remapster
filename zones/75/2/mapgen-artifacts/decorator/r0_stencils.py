import re
p='out/decor.svg'; s=open(p).read()
for n,(x,y) in dict(northwest=(896,1024),southwest=(960,1408),centre=(1024,1280),northeast=(1152,1024),southeast=(1088,1408)).items():
    s,a=re.subn(rf'<rect id="teleporter-{n}\.base"[^>]*/>',f'<use id="teleporter-{n}" data-layer="landmarks" href="#rm-teleporter-aht-urhgan" x="{x-10}" y="{y-10}" width="20" height="20"/>',s)
    s,b=re.subn(rf'<circle id="teleporter-{n}\.disc"[^>]*/>\n','',s)
    assert (a,b)==(1,1),n
open(p,'w').write(s)
