p='out/drawing.svg'; s=open(p).read()
def add(area,items):
    global s
    i=s.index('<g id="%s"'%area); j=s.index('</g>',i)
    s=s[:j]+''.join('<path id="%s" class="rm-f-floor_built" data-layer="context" data-covered="no" d="%s"/>\n'%t for t in items)+s[j:]
assert 'data-layer="context"' not in s
add('south-corridor',[('context-south','M979,928 L1005,928 L1005,976 L979,976 Z')])
add('east-corridors',[('context-east-upper','M1136,851 L1184,851 L1184,877 L1136,877 Z'),('context-east-lower','M1136,915 L1184,915 L1184,941 L1136,941 Z')])
open(p,'w').write(s)
