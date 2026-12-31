import re
p='out/decor.svg'; s=open(p,encoding='utf-8').read()
s,n=re.subn(r'<(?:circle|rect) id="platform-[^>]*/>\n','',s); assert n==10,n
for g,i,x,y in [('north-hall','nw',982,886),('north-hall','ne',1066,886),('west-room','west',960,992),('east-room','east',1088,992),('south-room','south',1024,1056)]:
    u=f'<use id="teleporter-{i}" data-layer="decorations" href="#rm-teleporter-aht-urhgan" x="{x-10}" y="{y-10}" width="20" height="20"/>\n'
    s,k=re.subn(rf'(<g id="{g}"[^>]*>\n(?:<use[^>]*>\n)*)',lambda m:m[1]+u,s); assert k==1
open(p,'w',encoding='utf-8').write(s)
