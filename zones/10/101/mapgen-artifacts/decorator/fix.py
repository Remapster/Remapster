import re
s=open('scratch/old.svg').read()
a='  <line id="stair-west-foot-14"'; assert s.count(a)==1 and 'stair-west-foot-13"' not in s
s=s.replace(a,'  <line id="stair-west-foot-13" class="rm-s-stair" data-layer="stairs" x1="586" y1="1305" x2="586" y2="1340"/>\n'+a)
m=re.findall(r'  <use id="drop-east-arm".*\n',s); assert len(m)==1
s=s.replace(m[0],m[0]+'  <use id="drop-south-arm" data-layer="decorations" href="#rm-one-way" x="1002" y="907.5" width="56" height="20" transform="rotate(-90 1024 918)"/>\n')
ids=re.findall(r' id="([^"]+)"',s); assert len(ids)==len(set(ids))
open('out/decor.svg','w').write(s)
