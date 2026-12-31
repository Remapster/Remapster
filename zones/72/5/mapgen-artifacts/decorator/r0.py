import re
p='out/decor.svg'; s=open(p).read()
mid={'west':(832,1088),'nw':(896,1024),'sw':(896,1152),'ne':(1024,1024),'se':(1024,1152),'east':(1349,1088)}
S=20
for n,(x,y) in mid.items():
    use=f'<use id="teleporter-{n}" data-layer="landmarks" href="#rm-teleporter-aht-urhgan" x="{x-S//2}" y="{y-S//2}" width="{S}" height="{S}"/>\n'
    s,a=re.subn(rf'<path id="platform-{n}" [^>]*/>\n',use,s)
    s,b=re.subn(rf'<circle id="platform-{n}-disc" [^>]*/>\n','',s)
    assert (a,b)==(1,1),n
open(p,'w').write(s)
