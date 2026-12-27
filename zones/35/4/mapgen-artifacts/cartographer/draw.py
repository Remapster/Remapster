# One hall, arm to the west, relative to its centre; turned for the others.
import re
OUT=[(-54,-7),(-54,-45),(-45,-54),(-8,-54),(-6,-58),(6,-58),(8,-54),(45,-54),(54,-45),(54,-8),(58,-6),(58,6),(54,8),(54,45),(45,54),(8,54),(6,58),(-6,58),(-8,54),(-45,54),(-54,45),(-54,7),
     (-119,7),(-119,10),(-133,18),(-151,8),(-151,-8),(-133,-18),(-119,-10),(-119,-7)]
PIT=[(-7,-38),(-7,-29),(-25,-29),(-29,-25),(-29,25),(-25,29),(-7,29),(-7,38),(-35,38),(-38,35),(-38,-35),(-35,-38)]
PIT2=[(-x,y) for x,y in PIT]
W=lambda p:p; E=lambda p:(-p[0],-p[1]); N=lambda p:(-p[1],p[0]); S=lambda p:(p[1],-p[0])
halls=[('north-hall','North Hall',1024,576,W,'wall-t116bc'),('west-hall','West Hall',512,960,S,'wall-t74b14'),
 ('east-hall','East Hall',1536,960,N,'wall-t0c77a'),('south-west-hall','South-West Hall',768,1536,E,'wall-tef0d6'),
 ('south-east-hall','South-East Hall',1280,1536,E,'wall-t5754b')]
def area(p): return sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(p,p[1:]+p[:1]))
def d(p,sign):
    if area(p)*sign<0:p=p[::-1]
    return 'M'+' L'.join(f'{x} {y}' for x,y in p)+' Z'
g=''
for n,(k,name,cx,cy,f,wid) in enumerate(halls,1):
    t=lambda P:[(cx+f(p)[0],cy+f(p)[1]) for p in P]
    o,a,b=t(OUT),t(PIT),t(PIT2)
    g+=f'''<g id="{k}" data-name="{name}">
<path id="floor-{n}" data-layer="floor-L0" class="rm-f-floor_built" d="{d(o,1)} {d(a,-1)} {d(b,-1)}"/>
<path id="{wid}" data-layer="walls" class="rm-s-wall_built" d="{d(o,1)}"/>
<path id="wall-{2*n-1}" data-layer="walls" data-pit="1" class="rm-s-wall_built" d="{d(a,1)}"/>
<path id="wall-{2*n}" data-layer="walls" data-pit="1" class="rm-s-wall_built" d="{d(b,1)}"/>
</g>
'''
s=open('out/drawing.svg').read()
s=s[:s.index('</defs>')+7]+'\n'+g+'</svg>\n'
open('out/drawing.svg','w').write(s)
