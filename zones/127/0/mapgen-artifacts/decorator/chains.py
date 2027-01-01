import re
dr=open('drawing.svg').read()
wall=lambda i: re.search(r'<path id="%s"[^>]* d="([^"]*)"'%i,dr)[1]
new={
'crystal-west-hall':('chain-west-hall',wall('wall-17'),''),
'crystal-east-hall':('chain-east-hall',wall('wall-18'),''),
'crystal-north-west':('chain-north-west','M458,870 L462,869 L480,870 L495,869 L507,868 L524,865 L536,859 L547,851 L549,850',' data-unreached="1"'),
'crystal-north-east':('chain-north-east','M675,846 L680,845 L690,845 L704,848 L720,853 L736,855 L752,854 L768,849 L784,845 L796,846 L800,846',' data-unreached="1"')}
s=open('out/decor.svg').read()
for k,(i,d,x) in new.items():
    s,n=re.subn(r'<path id="%s"[^>]*/>'%k,'<path id="%s" data-layer="decorations" class="rm-s-detail" data-chain="crystal-chain" d="%s"%s/>'%(i,d,x),s); assert n==1
open('out/decor.svg','w').write(s)
