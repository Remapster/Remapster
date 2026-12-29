p='out/drawing.svg'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r('L1039,666 L1039,704 L1009,704 L1009,666','L1039,666 L1039,686 L1009,686 L1009,666')
r('d="M1009,704 L1009,666','d="M1009,686 L1009,666')
r('L1039,666 L1039,704"/>','L1039,666 L1039,686"/>')
r('d="M1009,686 L1015,686"/>','d="M1009,686 L1039,686"/>')
r('<path id="wall-904" class="rm-s-wall_built" data-layer="walls" d="M1033,686 L1039,686"/>\n','')
r('<path id="floor-5" class="rm-f-floor_built" data-layer="context" d="M1009,704 L1039,704 L1039,740 L1009,740 Z"/>\n','')
open(p,'w').write(s)
