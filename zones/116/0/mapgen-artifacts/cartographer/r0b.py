p='out/drawing.svg'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('M655,525 L659,529 L667,550 L671,552 L681,550 L684,552 L684,536 L682,534 L665,530 L661,522 L652,520 L652,525 Z','M667,531 L667,550 L671,552 L681,550 L684,552 L684,536 L682,534 Z')
for i in (16,21,26): r(f'id="floor-{i}" data-layer="context"',f'id="floor-{i}" data-layer="context" data-covered="yes"')
open(p,'w').write(s)
