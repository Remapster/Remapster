import sys
s=open('scratch/base.svg').read(); v=sys.argv[1]
def rep(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
if v=='A': rep('M915,929 L915,895 L933,895 L933,929 Z','M918,929 L915,929 L915,895 L933,895 L933,929 L930,929 Z')
if v=='B':
    rep('L897,947 L915,929 L918,929"/>','L897,947 L915,929"/>\n<path id="wall-tbcfc7.1" class="rm-s-wall_built" data-layer="walls" d="M915,929 L918,929"/>')
    rep('d="M930,929 L933,929 L951,947','d="M933,929 L951,947')
    rep('<path id="wall-ta40ce"','<path id="wall-t458d2.1" class="rm-s-wall_built" data-layer="walls" d="M933,929 L930,929"/>\n<path id="wall-ta40ce"')
open('out/drawing.svg','w').write(s)
