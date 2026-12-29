import json
H=[]
def h(i,who,t,a,**k): H.append(dict(id=i,**({'for':who} if who else {}),text=t,applies_to=a,**k))
D,R='decorator','reviewer'
h('one-island',[R],'The map has no exit and no passage, so svgq.py reach finds the whole floor as one island. All of it hangs together through the openings; players come and go by teleporter.',{'box':[768,704,1280,1312]},meant=True)
h('narrow-openings',[D,R],'Every opening between a corridor and a chamber is 8 px, the width of the door (5 yalm), where the game map draws it as wide as the corridor (R-06 on the dungeon page). The openings that have no door in the brief have the same doorway in the data and the same width here.',{'box':[768,704,1280,1312]})
h('thin-door-walls',[R],'The wall at a doorway is about 6 px thick in the data. It is drawn as one line: on the chamber\'s side where the way leads into a chamber, in the middle where it joins two corridors. So the doors _23n, _23o, _23m and _23p lie 3 px beside their opening, and svgq.py doors reports "no line" for these four. They are open.',{'box':[768,704,1280,1312]})
h('blind-doors',[D,R],'The short stubs past the chamber walls in the texture map are closed door shapes with nothing behind. The wall is closed there on purpose, as on the game map.',{'box':[768,704,1280,1312]})
h('columns-left-out',[D,R],'The free-standing columns (about 6 px thick, in the middle of the four halls and of four chambers, and five thinner ones in the middle chamber) have no line: they are under 9 square yalms, and the game map draws none. The same goes for the column feet along the walls, which are what svgq.py finish lists as drops.',{'box':[768,704,1280,1312]})
h('raised-beds',[D,R],'Each of the four halls has four low three-cornered platforms with columns round its middle, about half a yalm above the floor. They have no line, as the game map draws none.',{'box':[768,704,1280,1312]})
h('stairs-north',[D],'Stairs, left as plain floor: from the north hall (0 yalm, north) up to the middle chamber (4 yalm, south). The steps run from about y 886 to y 905.',{'box':[1012,886,1036,905]})
h('stairs-south',[D],'Stairs, left as plain floor: from the south hall (0 yalm, south) up to the middle chamber (4 yalm, north). The steps run from about y 1015 to y 1034.',{'box':[1012,1015,1036,1034]})
for x,y in [(896,896),(1152,896),(832,1152),(1216,1152),(960,1280),(1088,1280)]:
    h(f'teleporter-{x}-{y}',[D],'A teleporter platform, about 1 yalm high with a blue disc (not water), stands in the middle of this chamber. Plain floor in the drawing; the chamber is a dead end without a landmark or label for it.',{'box':[x-10,y-10,x+10,y+10]})
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Bhaflau Remnants, map 75/3: cartographer, round r0

There were no remarks and no findings.

## What I drew

Four halls, seventeen smaller chambers and the corridors between them, on one level, with built walls on laid floor. The shapes come from the traced lines and agree with the game map. The east half mirrors the west half, as in the data.

## Different from the game map, on purpose

- Openings between corridors and chambers are as wide as the doors, 8 px. The game map draws them as wide as the corridors.
- Four corridors have a wall with an opening across them, at the doors _23s, _23r, _23l and _23q. The game map leaves these out.

## Simplified or left out

- The wall at a doorway is one line, not two lines 6 px apart. Corridors that lead into a chamber run about 6 px on, up to its wall.
- Small bumps at the chamber corners and column feet along the walls.
- Free-standing columns and the low platforms in the halls.
- The closed door shapes with nothing behind them.

## Checks

- `lint` finds nothing.
- `reach` finds one island: the map has no exits, and all its floor hangs together.
- `doors` reports "no line" at _23n, _23o, _23m and _23p. Their openings are drawn 3 px beside the door.
- `drops` lists only the feet of columns along the walls, 1.6 yalms at most. None has a line.

## Unsure

- Whether the low platforms in the halls should show. They are about half a yalm high, and the game map draws none.
- The 4 yalm between the lower and the upper halls hardly shows in the floor's tone. I left the heights as mapgen sets them.
''')
