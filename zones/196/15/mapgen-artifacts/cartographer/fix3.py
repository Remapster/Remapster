import json
p='scratch/draw.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("add('caverns', 'floor-L0', FF, ' '.join(rings + pil), 'floor-1')",
"""# the open shaft in the north-east cavern (F001): people can drop to the tunnel of another map below
shaft = [(1191, 739), (1194, 739), (1195, 740), (1195, 743), (1194, 744), (1191, 744), (1190, 743), (1190, 740)]
add('caverns', 'floor-L0', FF, ' '.join(rings + pil + [hole(shaft)]), 'floor-1')
add('caverns', 'walls', N, hole(shaft), 'wall-17', hole='1')""")
r("add(H, 'walls', B, 'M1012,908 L1039,908', 'ledge-2')","""add(H, 'walls', B, 'M1012,908 L1039,908', 'ledge-2')
add(H, 'walls', B, 'M947,904 L947,928', 'ledge-4')""")
open(p,'w').write(s)
