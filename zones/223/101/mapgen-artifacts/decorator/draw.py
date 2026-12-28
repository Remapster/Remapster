import re
p='out/decor.svg'; s=open(p).read()
G={}
def add(g,x): G.setdefault(g,[]).append(x)
def stair(g,i,d): add(g,f'<path id="{i}" data-layer="stairs" class="rm-s-stair" d="{d}"/>')
stair('deck-stairs','stairs-deck',' '.join(f'M973,{y} L1075,{y}' for y in range(876,1054,6)))
stair('bridge','stairs-bridge',' '.join(f'M973,{y} L1075,{y}' for y in range(693,793,6)))
stair('side-rooms','stairs-west',' '.join(f'M{x},797 L{x},891' for x in range(922,973,6)))
stair('side-rooms','stairs-east',' '.join(f'M{x},797 L{x},891' for x in range(1126,1075,-6)))
def solid(g,i,fill,front):
    # fills and line ends stay 2 px off the walls, so that no wall gets thinner
    add(g,f'<path id="{i}" data-layer="decorations" class="rm-f-paper" d="{fill} Z"/>')
    add(g,f'<path id="{i}-edge" data-layer="decorations" class="rm-s-decoration" d="{front}"/>')
solid('bridge','desk-west','M874,534 L908,534 L908,690 L874,690','M908,534 L908,690 L874,690')
solid('bridge','desk-east','M1174,534 L1140,534 L1140,690 L1174,690','M1140,534 L1140,690 L1174,690')
solid('bridge','engine-west','M824,692 L868,692 L868,795 L824,795','M868,692 L868,795')
solid('bridge','engine-east','M1224,692 L1180,692 L1180,795 L1224,795','M1180,692 L1180,795')
solid('saloon','counter-west','M874,1421 L896,1421 L896,1474 L886,1488 L886,1556 L874,1556','M874,1421 L896,1421 L896,1474 L886,1488 L886,1556 L874,1556')
solid('saloon','counter-east','M1174,1421 L1162,1421 L1162,1488 L1152,1502 L1152,1556 L1174,1556','M1174,1421 L1162,1421 L1162,1488 L1152,1502 L1152,1556 L1174,1556')
for g,xs in G.items():
    s=re.sub(rf'(<g id="{g}"[^>]*>\n).*?(</g>)',lambda m:m[1]+'\n'.join(xs)+'\n'+m[2],s,flags=re.S)
open(p,'w').write(s)
