p='out/decor.svg'; s=open(p).read()
def line(i,x,a,b): return f'<path id="{i}" class="rm-s-stair" data-layer="stairs" d="M{x},{a} L{x},{b}"/>'
hall=[];ent=[]
for n,x in enumerate(range(1094,1145,5)): ent.append(line(f'stair-lower-{n+1}',x,922,934))
for n,x in enumerate(range(1146,1100,-5)): ent.append(line(f'stair-upper-{n+1}',x,858,870))
P={'nw':(921,992,(928,932)),'sw':(921,1120,(928,932)),'ne':(1191,992,(1184,1180)),'se':(1191,1120,(1184,1180)),'west':(1014,1056,(1007,1003)),'east':(1098,1056,(1105,1109))}
for k,(x,y,xs) in P.items():
    for n,sx in enumerate(xs): hall.append(line(f'steps-{k}-{n+1}',sx,y-2,y+2))
    hall.append(f'<circle id="device-{k}" class="rm-f-ink_deco" data-layer="decorations" cx="{x}" cy="{y}" r="2"/>')
dome=['<circle id="dome" class="rm-f-paper rm-s-building" data-layer="landmarks" cx="1120" cy="1248" r="8"/>','<circle id="dome-eye" class="rm-s-decoration" data-layer="landmarks" cx="1120" cy="1248" r="3"/>']
for g,l in (('great-hall',hall),('entrance',ent),('south-wing',dome)):
    i=s.index('>',s.index(f'<g id="{g}"'))+1
    s=s[:i]+'\n'+'\n'.join(l)+s[i:]
open(p,'w').write(s)
