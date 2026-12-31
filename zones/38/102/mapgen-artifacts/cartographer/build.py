import re,subprocess
t=subprocess.run(['./mgpy','measure.py','contour','440','500','1610','1540','--level','-5','--smooth','3','--tol','0.8'],capture_output=True,text=True).stdout
rim=re.search(r'd="(.*?)"',t).group(1)
def P(s): return 'M'+' L'.join(s.split())+' Z'
w=P("778,1094 870,1094 870,1186 778,1186")
e=P("1156,704 1260,704 1260,808 1156,808")
B='class="rm-s-wall_built" data-layer="walls"'
g=f'''<g id="platform" data-name="Platform">
<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" d="{rim}"/>
<path id="wall-1" class="rm-s-wall" data-layer="walls" d="{rim}"/>
<path id="wall-2" {B} d="M748,716 L748,772"/>
</g>
<g id="west-ruin" data-name="West ruin">
<path id="floor-2" class="rm-f-floor_built" data-layer="floor-L0" d="{w}"/>
</g>
<g id="east-ruin" data-name="East ruin">
<path id="floor-3" class="rm-f-floor_built" data-layer="floor-L0" d="{e}"/>
<path id="wall-3" {B} d="M1181,729 L1156,704"/>
<path id="wall-4" {B} d="M1235,729 L1260,704"/>
<path id="wall-5" {B} d="M1181,781 L1156,808"/>
<path id="wall-6" {B} d="M1235,781 L1260,808"/>
</g>
'''
s=open('drawing.svg').read()
open('out/drawing.svg','w').write(s.replace('</svg>',g+'</svg>'))
