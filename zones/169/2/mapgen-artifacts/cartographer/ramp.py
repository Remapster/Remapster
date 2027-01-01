p='out/drawing.svg'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('d="M1000,1050 L991,1050 L988,1051 ','d="M990,1050 L988,1051 ')
r('L1056,1050 L1000,1050"/>','L1056,1050 L1003,1050"/>')
h='<path id="%s" data-layer="walls-hidden" class="rm-s-wall_built" d="%s"/>\n'
a='d="M1050,1075 L1062,1075"/>\n'
r(a,a+h%('wall-122','M1003,1050 L1003,1054 L1037,1054')+h%('wall-123','M993,1050 L993,1058 L1037,1058')+h%('wall-124','M990,1050 L1003,1050'))
open(p,'w').write(s)
