p='out/decor.svg'; s=open(p).read()
def add(g,x):
    global s
    i=s.index('<g id="%s"'%g); j=s.index('</g>',i); s=s[:j]+x+'\n'+s[j:]
def flight(g,i,x0,y0,x1,y1,vert):
    d=' '.join(f'M{x0},{y} L{x1},{y}' for y in range(y0,y1+1,5)) if vert else ' '.join(f'M{x},{y0} L{x},{y1}' for x in range(x0,x1+1,5))
    for n,l in enumerate(d.split(' M')):
        add(g,f'<path id="{i}-{n+1}" class="rm-s-stair" data-layer="stairs" d="{l if n==0 else "M"+l}"/>')
flight('centre-lift','stair-centre-north',1018,950,1030,970,True)
flight('west-rooms','stair-west',886,1082,906,1094,False)
flight('east-rooms','stair-east',1142,1082,1162,1094,False)
flight('west-rooms','stair-south-west',762,1206,774,1226,True)
flight('east-rooms','stair-south-east',1274,1206,1286,1226,True)
for g,x,y in (('north-west-room',960,768),('north-east-room',1088,768),('centre-lift',1024,896),('south-west-room',896,1152),('south-east-room',1152,1152)):
    add(g,f'<circle id="teleporter-{g}" class="rm-s-decoration" data-layer="decorations" cx="{x}" cy="{y}" r="7"/>')
open(p,'w').write(s)
