import re
p='out/decor.svg'; t=open(p).read()
for i in ('watchtower.j9','hut.beastmen'): t,n=re.subn(rf'<use id="{re.escape(i)}"[^>]*/>\n','',t); assert n==1
def mv(i,x,y,s):
    global t
    r=f'<use id="watchtower.{i}" data-layer="landmarks" href="#rm-tower" x="{x-15*s:.1f}" y="{y-32*s:.1f}" width="{30*s:g}" height="{34*s:.1f}"/>'
    t,n=re.subn(rf'<use id="watchtower.{i}"[^>]*/>',r,t); assert n==1
mv('g8',843,981,.9); mv('f9-west',735,1124,.9); mv('i6',1155,779,.9)
i=t.index('<path id="house.twin-towers"')
t=t[:i]+'<circle id="fort.west-roof" data-layer="landmarks" class="rm-f-paper rm-s-decoration" cx="539" cy="1260" r="3"/>\n'+t[i:]
open(p,'w').write(t)
