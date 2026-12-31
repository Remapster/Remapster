p='out/drawing.svg'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r('L963,1180 L971,1180 L971,1205 L963,1213"/>','L963,1180 L971,1180"/>\n<path id="wall-3" class="rm-s-wall_built" data-layer="walls" data-unreached="1" d="M971,1180 L971,1205 L963,1213"/>')
r('L1085,1180 L1077,1180 L1077,1205 L1085,1213"/>','L1085,1180 L1077,1180"/>\n<path id="wall-4" class="rm-s-wall_built" data-layer="walls" data-unreached="1" d="M1077,1180 L1077,1205 L1085,1213"/>')
r('<path id="wall-1" class="rm-s-wall_built" data-layer="walls" d=','<path id="wall-1" class="rm-s-wall_built" data-layer="walls" data-unreached="1" d=')
open(p,'w').write(s)
