import re
p='out/drawing.svg'; s=open(p).read()
def line(i,new):
    global s
    s,n=re.subn(r'<path id="%s" [^>]*/>'%i,new,s); assert n==1,i
line('floor-4','<path id="floor-4" class="rm-f-floor_built" data-layer="context" data-covered="yes" fill-rule="evenodd" d="M948,1050 L912,1050 L912,1061 L948,1061 Z"/>')
line('floor-6','<path id="floor-6" class="rm-f-floor_built" data-layer="floor-L0" fill-rule="evenodd" d="M966,1050 L948,1050 L948,1061 L956,1061 L966,1054 Z"/>')
line('wall-5','<path id="wall-5" class="rm-s-wall_built" data-layer="walls-hidden" d="M966,1050 L948,1050"/>\n<path id="wall-6" class="rm-s-wall_built" data-layer="walls-hidden" d="M956,1061 L948,1061"/>')
open(p,'w').write(s)
