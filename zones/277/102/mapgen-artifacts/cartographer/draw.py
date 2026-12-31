import re,json
q=[(1024,601),(931,694),(931,739),(866,804),(804,804),(804,866),(739,931),(683,931),(662,952),(605,952),(533,1024)]
m=lambda p:(2048-p[0],p[1]); n=lambda p:(p[0],2048-p[1])
left=q+[n(p) for p in reversed(q[:-1])]
hall=left+[m(p) for p in reversed(left[1:-1])]
up=[(1703,1024),(1775,952),(1970,952),(1826,808),(1971,663),(1984,676)]
wall=[(2048,829),(1962,915),(2048,1001)]
d=lambda ps,z='':'M'+' L'.join('%d,%d'%p for p in ps)+z
lower=[n(p) for p in reversed(up[1:])]
wl=[n(p) for p in reversed(wall)]
floor=up+lower
f='<path id="%s" class="rm-f-floor_built" data-layer="floor-L0" d="%s"/>\n'
w='<path id="%s" class="rm-s-wall_built" data-layer="walls"%s d="%s"/>\n'
u=' data-unreached="1"'
g='<g id="hall" data-name="Hall">\n'+f%('floor-1',d(hall,' Z'))+w%('ledge-1','',d(hall,' Z'))+'</g>\n'
g+='<g id="east-platform" data-name="East platform">\n'+f%('floor-2',d(floor,' Z'))+w%('ledge-2',u,d(lower+up))+'</g>\n'
s=open('out/drawing.svg').read()
s=re.sub(r'(</defs>).*</svg>',lambda k:k[1]+'\n'+g+'</svg>',s,flags=re.S)
open('out/drawing.svg','w').write(s)
