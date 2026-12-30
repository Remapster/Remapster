import re
p='out/drawing.svg'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r('d="M454,1005 L454,1015 L459,1023 L461,1033 L477,1038','d="M454,1005 L454,1015 L457,1019 L470,1036 L477,1038')
m=re.search(r'<path id="wall-tc6250".*?d="(.*?)"/>',s)
a,b=m.group(1).split(' L459,1023 L461,1033 ')
assert a.endswith('L454,1015') and b.startswith('L477,1038')
r(m.group(0),'<path id="wall-tc6250" class="rm-s-wall" data-layer="walls" d="%s L457,1019"/>\n<path id="wall-97" class="rm-s-wall" data-layer="walls" d="M470,1036 %s"/>'%(a,b))
r('<path id="wall-1" ','<path id="floor-21" class="rm-f-floor_field" data-layer="context" data-covered="yes" d="M457,1019 L431,1039 L444,1056 L470,1036 Z"/>\n<path id="wall-1" ')
open(p,'w').write(s)
