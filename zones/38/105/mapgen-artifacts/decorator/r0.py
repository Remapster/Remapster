import re,json,math
p='out/decor.svg';t=open(p).read()
for n,x,y in(('north',812,640),('east',1388,736),('west',428,1024),('south',1104,1216)):
    a=f'<path id="arch-{n}" class="rm-f-paper rm-s-building"';assert a in t
    t=t.replace(a,a.replace('building','decoration'))
    l,r,u,d=x-10,x+10,y-10,y+10
    c=f'<path id="arch-{n}-piers" class="rm-s-building" data-layer="landmarks" d="M{l},{u+4} V{u} H{l+4} M{r-4},{u} H{r} V{u+4} M{r},{d-4} V{d} H{r-4} M{l+4},{d} H{l} V{d-4}"/>\n'
    m=f'<circle id="arch-{n}-middle"';assert m in t
    t=t.replace(m,c+m)
m='<use id="tree-580-1023"';assert m in t
t=t.replace(m,'<use id="rock-529-1243" href="#rm-rock" data-layer="decorations" x="515" y="1225" width="28" height="20"/>\n'+m)
f=.92;x,y=1224,1455
m='<use id="mesh-08"';assert m in t
t=t.replace(m,f'<use id="tree-{x}-{y}" href="#rm-tree" data-layer="decorations" x="{x-22*f:.1f}" y="{y-50*f:.1f}" width="{44*f:.1f}" height="{52*f:.1f}"/>\n'+m)
open(p,'w').write(t)
