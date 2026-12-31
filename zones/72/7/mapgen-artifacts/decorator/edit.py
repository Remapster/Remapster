import re
p='out/decor.svg'; s=open(p).read()
for a,b in (('basin-terrace-step','platform-terrace'),('basin-south-step','platform-south')):
    x,y=(945,1014) if 'terrace' in a else (972,1056)
    s,n=re.subn(r'<rect id="%s"[^>]*/>'%a,f'<use id="{b}" data-layer="landmarks" href="#rm-teleporter-aht-urhgan" x="{x}" y="{y}" width="20" height="20"/>',s); assert n==1
s,n=re.subn(r'<circle id="basin-(terrace|south)-water"[^>]*/>\n','',s); assert n==2
open(p,'w').write(s)
