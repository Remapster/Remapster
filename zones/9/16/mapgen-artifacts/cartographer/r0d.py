import re
p='out/drawing.svg'; s=open(p).read()
s,n=re.subn(r'<path id="floor-5"[^>]*/>','<path id="floor-5" class="rm-f-floor_built" data-layer="context" data-covered="no" d="M1136,851 L1171,851 L1171,877 L1136,877 Z"/>\n<path id="floor-6" class="rm-f-floor_built" data-layer="context" data-covered="no" d="M1136,915 L1171,915 L1171,941 L1136,941 Z"/>',s); assert n==1
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
W='class="rm-s-wall_built" data-layer="walls"'
r('d="M1083,851 L1197,851 L1197,941 L1083,941"','d="M1083,851 L1136,851"')
r('d="M1083,877 L1171,877 L1171,915 L1083,915"',f'd="M1083,877 L1136,877"/>\n<path id="wall-4" {W} d="M1083,915 L1136,915"/>\n<path id="wall-5" {W} d="M1083,941 L1136,941"')
open(p,'w').write(s)
