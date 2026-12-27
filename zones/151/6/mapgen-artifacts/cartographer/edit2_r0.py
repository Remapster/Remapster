import re
p='out/drawing.svg'; s=open(p).read()
def edit(i,a,b):
    global s
    l=re.search(r'<path id="%s"[^>]*/>'%i,s).group(0); assert l.count(a)==1,(i,a); s=s.replace(l,l.replace(a,b))
edit('wall-tb51c6','M966,1031','M966,1029'); edit('floor-3','M966,1031 L974,1026','M966,1031 L966,1029 L974,1026')
edit('floor-2','L1110,988 L1110,996','L1106,988 L1106,996')
for i,d in(('wall-t28436','M1146,1050 L1136,1049 L1122,1036'),('wall-6','M1146,1062 L1133,1061 L1126,1058 L1108,1052')):
    l=re.search(r'<path id="%s"[^>]*/>'%i,s).group(0)
    s=s.replace(l,'<path id="%s" data-layer="walls" class="rm-s-trail" d="%s"/>'%(i,d))
open(p,'w').write(s)
