p='out/drawing.svg'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('d="M1076,1432 L1076,1626 L923,1626 L923,1563 L974,1563 L974,1432"/>','d="M1076,1432 L1076,1626 L860,1626"/>\n<path id="wall-stairwell-west" data-layer="walls-hidden" class="rm-s-wall_built" d="M923,1563 L974,1563 L974,1432"/>')
r('d="M923,1563 L974,1563 L974,1626 L923,1626 Z"','d="M883,1563 L974,1563 L974,1626 L883,1626 Z"')
open(p,'w').write(s)
