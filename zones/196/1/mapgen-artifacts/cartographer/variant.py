import re,sys
v=sys.argv[1]; s=open('scratch/with_sides.svg').read()
def rep(i,f):
    global s; o=re.search(r'<path id="%s"[^>]*/>\n'%i,s).group(0); s=s.replace(o,f(o))
if v in 'AB':   # middle: the piece north of the deck as its own line
    for i,x,n in (('wall-12',986,'wall-16'),('wall-13',998,'wall-17')):
        rep(i,lambda o:re.sub(r' d="[^"]*"',f' d="M{x},810 L{x},774"',o)+f'<path id="{n}" class="'+('rm-s-trail" data-layer="walls"' if v=='A' else 'rm-s-wall_built" data-layer="walls-hidden"')+f' d="M{x},774 L{x},760"/>\n')
if v=='C':   # floor split at the deck wall
    rep('floor-11',lambda o:re.sub(r' d="[^"]*"',' d="M986,810 L986,774 L998,774 L998,810 Z"',o)+'<path id="floor-13" class="rm-f-floor_field" data-layer="context" data-covered="yes" d="M986,774 L986,760 L998,760 L998,774 Z"/>\n')
    s=re.sub(r'(id="wall-1[23]".*?),760"',r'\1,774"',s)
open('out/drawing.svg','w').write(s)
