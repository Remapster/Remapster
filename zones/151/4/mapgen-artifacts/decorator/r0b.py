import json
p='out/decor.svg';s=open(p).read()
ys=list(range(1098,1149,5))+list(range(1156,1177,5))
g='<g id="entrance-corridor" data-name="Entrance Corridor">\n'
assert g in s
s=s.replace(g,g+''.join(f'<path id="stair-entrance-{i}" data-layer="stairs" class="rm-s-stair" d="M987.5,{y} L996.5,{y}"/>\n' for i,y in enumerate(ys,1)))
open(p,'w').write(s)
H=[
("beyond-game-map-decor",["reviewer"],[908,572,1130,1050],"The game map stops at about y 904 and shows no landmarks, water or names, only its title. The channels, fire bowls and statue come from the pictures and the 3D view. The map has no labels: the game map prints none, the brief lists no exits, and passages get none (N-12)."),
("nests-no-lines",["reviewer"],[908,744,1076,818],"The six nests have no lines of their own any more. The arena wall now bends round the foot of each one, and the old half-rounds beside it read as a second wall on open ground. The tops overhang the wall line by a few px, 17 yalm up."),
("channel-water-unsure",["reviewer","cartographer"],[974,779,1010,816],"The two channels are filled as water because the data flags it at 55.3 to 55.6 yalm and the cartographer cut them out as water. In the 3D view they look like dark, dry trenches with no water surface, so the water is unsure. If the reviewer judges them pits, the water shapes go and the cartographer marks them as pits. The two small water boxes at y 774 to 778 lie under the block north of the channels and are not drawn."),
("trap-floor-plain",["reviewer"],[978,850,1006,878],"The trap floor, door _478, has no sign, arrow or label: it is plain floor by R-07. The small ring north of it is the statue."),
("entrance-stairs",["reviewer","cartographer"],[986,1097,998,1178],"The entrance corridor has steps, against the earlier note 'slopes', which saw a smooth slope. Seen from below in 3D there are two flights, y 1097 to 1147 and y 1155 to 1178, with a flat landing between. The real treads are about 1.5 to 2 px deep, so the lines are fewer than the steps (F-08). The north corridor and the ramps of the arena show no steps and stay plain."),
("north-drop-arrow",["reviewer","cartographer"],[972,528,1004,632],"The one-way arrow at the ledge y 588 is the stencil in its own size, 112 px, in a corridor 12 px wide. Its light border therefore pales the corridor walls and the ledge, and its head (y 528 to 552) lies past the end of the drawn way, which stops at y 544. If the context floor floor-2 ran on to about y 512, the head would lie on floor. The decorator has no way to make the stencil smaller."),
]
json.dump([{"id":i,"for":f,"applies_to":{"box":b},"text":t} for i,f,b,t in H],open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write('''# Decor notes, 151/4

Regeneration run of 2026-12-27, round r0: the decor brought to the style guide of today. There were no findings and no remarks.

## Changed

- Drop to map 2 (y 588): the red line and triangle are gone; the one-way arrow of E-09 lies across the ledge, pointing north.
- Trap floor: its red box, triangle and label are gone. It is plain floor and has a label only where the game map or a remark names it (R-07).
- Entrance corridor: stairs drawn, two flights with a landing between. An earlier note called it a smooth slope; the 3D view from below shows steps.
- Nests: the six thin half-rounds are gone, as the arena wall now bends round each nest.
- Statue in the trap room: a small landmark with paper inside, in the wall colour.
- Channels: the water now ends at y 814, with the floor's cut-out.
- The style block in decor.svg is that of today's tokens.css.

The fire bowls are unchanged. The map has no labels: the game map prints no names and the brief lists no exits.

## Unsure

- Channels: the data flags water, the 3D view shows dark, dry trenches. They stay water for now.
- The arrow is large for the 12 px corridor. It pales the walls beside it, and its head lies past the end of the drawn way. A longer way north would help; it is in the handoff for the cartographer.
- Nests: without lines of their own, only the bends of the wall show them.
''')
