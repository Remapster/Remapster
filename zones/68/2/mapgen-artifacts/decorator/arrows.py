import re
p='out/decor.svg';s=open(p).read()
A={'north-crossing':(1121,926,-1),'centre-west':(1183,995,-86),'centre-east':(1248,995,-86),'passage-68-5':(990,1117,0),'passage-68-7':(1182,1251,-90),'round-chamber':(1438,988,205)}
for k,(x,y,a) in A.items():
    s,n=re.subn(r'<use id="oneway\.'+k+r'"[^>]*/>',f'<use id="oneway.{k}" data-layer="decorations" href="#rm-one-way" x="{x-44}" y="{y-21}" width="112" height="40" transform="rotate({a} {x} {y})"/>',s);assert n==1
open(p,'w').write(s)
