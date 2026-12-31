import json,re
p='out/drawing.svg'; s=open(p).read()
for w in ('wall-1','wall-3'):
    a=f'id="{w}" class="rm-s-wall" data-layer="walls"'; assert s.count(a)==1
    s=s.replace(a,a+' data-unreached="1"')
# shared end points of the new ledge, in the floor and the two walls
for a,b in (('L729,712 L733,719','L729,712 L731,716 L733,719'),('L720,763 L712,759','L720,763 L715,760 L712,759')):
    assert s.count(a)==2,a
    s=s.replace(a,b)
k='<path id="ledge-t1ce37"'; assert s.count(k)==1
s=s.replace(k,'<path id="ledge-38" class="rm-s-wall" data-layer="walls" d="M731,716 L728,724 L728,740 L727,747 L723,749 L719,749 L717,752 L715,760"/>\n'+k)
open(p,'w').write(s)
