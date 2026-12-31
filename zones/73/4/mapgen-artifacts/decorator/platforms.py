import re
p='out/decor.svg'; s=open(p).read()
for old,new,x,y in (('platform-north','north-chamber',1024,960),('teleporter-north-east','north-east-chamber',1088,896),
                ('platform-south','south-chamber',1024,1088),('teleporter-south-west','south-west-chamber',960,1152)):
    s,n=re.subn(rf'<rect id="{old}"[^>]*/>\n<circle id="{old}-disc"[^>]*/>',
      f'<use id="teleporter-platform-{new}" data-layer="landmarks" href="#rm-teleporter-aht-urhgan" x="{x-10}" y="{y-10}" width="20" height="20"/>',s)
    assert n==1,old
open(p,'w').write(s)
