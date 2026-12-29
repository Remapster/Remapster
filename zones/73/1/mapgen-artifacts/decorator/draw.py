import re
p='out/decor.svg'; s=open(p).read()
F=[('north-west-wing',832,896,'h'),('north-west-wing',832,1024,'h'),('north-east-wing',1088,896,'h'),('south-west-wing',832,1280,'h'),('south-east-wing',1088,1152,'h'),('south-east-wing',1088,1280,'h'),('north-west-wing',768,960,'v'),('north-east-wing',1024,960,'v'),('north-east-wing',1152,960,'v'),('south-west-wing',768,1216,'v'),('south-west-wing',896,1216,'v'),('south-east-wing',1152,1216,'v'),('south-corridor',960,1216,'v'),('south-corridor',960,1280,'v')]
T=[('north-west-wing',832,960,'c'),('north-east-wing',1088,960,'b'),('south-west-wing',832,1216,'d'),('south-east-wing',1088,1216,'a')]
g={}
for a,x,y,o in F:
    for i,d in enumerate((-10,-5,0,5,10),1):
        q=f'M{x+d},{y-6} L{x+d},{y+6}' if o=='h' else f'M{x-6},{y+d} L{x+6},{y+d}'
        g.setdefault(a,[]).append(f'<path id="stair-{x}-{y}-{i}" data-layer="stairs" class="rm-s-stair" d="{q}"/>')
for a,x,y,n in T:
    g[a].append(f'<rect id="teleporter-{n}-base" data-layer="decorations" class="rm-s-decoration" x="{x-10}" y="{y-10}" width="20" height="20"/>')
    g[a].append(f'<circle id="teleporter-{n}" data-layer="decorations" class="rm-s-decoration" cx="{x}" cy="{y}" r="6"/>')
for a,l in g.items():
    s,n=re.subn(rf'(<g id="{a}"[^>]*>\n).*?(</g>)',lambda m:m[1]+'\n'.join(l)+'\n'+m[2],s,flags=re.S); assert n==1
open(p,'w').write(s)
