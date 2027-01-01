import sys
s=open('scratch/base.svg').read(); v=sys.argv[1]
W,E='L1079,1200 L1078,1198 L1078,1106 Z','L1097,1200 L1098,1198 L1098,1106 Z'
assert W in s and E in s
if v=='A': w,e='L1079,1200 Z','L1097,1200 Z'
if v=='B': w,e='L1079,1200 L1080,1198 L1080,1106 Z','L1097,1200 L1096,1198 L1096,1106 Z'
if v=='C': w,e='L1079,1200 Z','L1097,1200 Z'
s=s.replace(W,w).replace(E,e)
if v=='C':
    for i in('41','42'): s=s.replace(f'id="wall-{i}" class="rm-s-wall"',f'id="wall-{i}" class="rm-s-wall_built"')
open('out/drawing.svg','w').write(s)
