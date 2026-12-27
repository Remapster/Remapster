s=open('out/drawing.svg').read()
def sub(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
C='<path id="%s" class="rm-f-floor_built" data-layer="context" d="%s"/>\n'
sub('id="wall-33" class="rm-s-wall_built" data-layer="walls-hidden"','id="wall-33" class="rm-s-wall_built" data-layer="walls"')
sub('id="wall-34" class="rm-s-wall_built" data-layer="walls-hidden"','id="wall-34" class="rm-s-wall_built" data-layer="walls"')
sub('d="M1013,835 L1013,788 L971,788 L971,835 L981,835 L981,798 L1003,798 L1003,835 Z"/>\n','d="M1013,803 L1013,788 L971,788 L971,835 L981,835 L981,798 L1003,798 L1003,803 Z"/>\n'+C%('floor-40','M1003,803 L1013,803 L1013,835 L1003,835 Z'))
sub('d="M1013,835 L1013,788 L971,788 L971,835"','d="M1013,803 L1013,788 L971,788 L971,835"')
sub('d="M981,835 L981,798 L1003,798 L1003,835"','d="M981,835 L981,798 L1003,798 L1003,803"')
sub('d="M971,1277 L971,1323 L1013,1323 L1013,1277 L1003,1277 L1003,1313 L981,1313 L981,1277 Z"/>\n','d="M971,1277 L971,1323 L1013,1323 L1013,1309 L1003,1309 L1003,1313 L981,1313 L981,1277 Z"/>\n'+C%('floor-41','M1003,1277 L1013,1277 L1013,1309 L1003,1309 Z'))
sub('d="M971,1277 L971,1323 L981,1323 L1013,1323 L1013,1277"','d="M971,1277 L971,1323 L1013,1323 L1013,1309"')
sub('d="M1003,1277 L1003,1313 L981,1313 L981,1277"','d="M1003,1309 L1003,1313 L981,1313 L981,1277"')
open('out/drawing.svg','w').write(s)
