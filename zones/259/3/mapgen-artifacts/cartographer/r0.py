p='out/drawing.svg'; s=open(p,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r('L801,887 L960,887 L960,905 L801,905','L801,887 L928,887 L928,905 L801,905')
r('L801,863 L801,887 L960,887"/>','L801,863 L801,887 L928,887"/>')
r('d="M960,905 L801,905','d="M928,905 L801,905')
r('<path id="floor-57" class="rm-f-floor_built" data-layer="context" d="M960,887 L1000,887 L1000,905 L960,905 Z"/>','<path id="wall-58" class="rm-s-wall_built" data-layer="walls" d="M928,887 L928,905"/>')
open(p,'w',encoding='utf-8').write(s)
