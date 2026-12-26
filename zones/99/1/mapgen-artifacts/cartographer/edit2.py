p='out/drawing.svg'; s=open(p).read()
def r(a,b,n):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r('L822,1043 L822,1050 L826,1050 L826,1043 L851,1043','L851,1043',2)
r('L826,1069 L826,1062 L822,1062 L822,1069 L790,1069','L790,1069',2)
r('<g id="great-hall"','''<g id="gate" data-name="Gate">
<path id="wall-t5a587" data-layer="walls" class="rm-s-wall_built" d="M824,1043 L824,1050"/>
<path id="wall-t7d070" data-layer="walls" class="rm-s-wall_built" d="M824,1069 L824,1062"/>
</g>
<g id="great-hall"''',1)
r('id="floor-5" data-layer="context"','id="floor-5" data-layer="context" data-covered="no"',1)
open(p,'w').write(s)
