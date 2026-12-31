p='out/drawing.svg'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r('1220 882 1140 882 1140 894 1220 894','1220 882 1118 882 1118 894 1220 894')
r('d="M 1140 894 1220 894','d="M 1118 894 1220 894')
r('1220 882 1140 882"/>','1220 882 1118 882"/>')
r('<path id="floor-90" class="rm-f-floor_built" data-layer="context" d="M 1106 882 1140 882 1140 894 1106 894 Z"/>\n','')
r('<path id="wall-65" class="rm-s-wall_built" data-layer="walls"','<path id="wall-65" class="rm-s-wall_built" data-layer="walls" data-unreached="1"')
r('<g id="east-hall"','<g id="west-shaft" data-name="Open shaft in the west">\n<path id="wall-66" class="rm-s-wall_built" data-layer="walls" data-pit="1" d="M 974 817 1118 817 1118 961 974 961 Z"/>\n</g>\n<g id="east-hall"')
open(p,'w').write(s)
