p='out/drawing.svg'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('L1682,914 L1701,900 L1730,900 L1757,908 L1792,907"/>','L1682,914 L1701,900"/>\n<path id="wall-13" data-layer="walls" class="rm-s-wall" d="M1730,900 L1757,908 L1792,907"/>')
r('<path id="wall-5" data-layer="walls"','<path id="wall-5" data-layer="walls" data-pit="1"')
r('L1733,917 L1730,900"/>','L1733,917 L1730,900 Z"/>')
r('<path id="wall-t3089e" data-layer="walls"','<path id="wall-t3089e" data-layer="walls" data-pit="1"')
open(p,'w').write(s)
