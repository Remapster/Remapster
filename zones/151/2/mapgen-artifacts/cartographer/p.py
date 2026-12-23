s=open('scratch/draw.py').read()
s=s.replace("s=open('drawing.svg').read()","""for i,p in (('wall-tea386','1087,1235 1087,1242'),('wall-1','1087,1254 1087,1261')):
    out['south-hall'].append(f'<path id="{i}" class="{W}" data-layer="walls" d="{d(P(p))}"/>')
s=open('drawing.svg').read()""",1)
open('scratch/draw.py','w').write(s)
import json
J=[
("ring-openings",[920,984,1064,1128],"The two large holes inside the ring are open drops to the floor of a hall on another map of the zone: no floor on purpose. Their uneven edges are ledges, as on the game's map."),
("open-ends",None,"Five corridors end open on purpose, where they go on in another map of the zone: (992, 768), (896, 864), (1280, 992), (832, 1120), (1152, 1184). The short floor past each is context: it only shows that the way goes on, and its direction is taken straight on. The game's map closes the north one at about (992, 780); this map leaves it open."),
("secret-wall",[1080,1232,1134,1264],"The wall across the south hall at x 1087 is a stone wall that is itself the door _47n. The game's map leaves it out. It is drawn as two short pieces with an opening of 12 px, wider than the door's box of 6 px, so that the end behind it reads as reachable. In the game the stone fills the whole width until it opens."),
("idol-platform",[1104,976,1136,1008],"The small open ring in this room is the edge of a raised platform with a dark metal idol, open to the west where its ramp comes up. Its two free ends are meant. The game's map does not draw it; an idol landmark at (1124, 992) would explain it."),
("pillars",[904,968,1084,1148],"The feet of four rock pillars on the ring, at about (916, 1032), (916, 1076), (1004, 1096) and (1032, 980), are left out, as on the game's map; the drops check lists them."),
("no-exits",None,"The map has no zone lines, so svgq reach calls the whole floor one island. All of it is connected."),
]
json.dump([{"id":i,"for":["decorator","reviewer"],"text":t,**({"applies_to":{"box":b}} if b else {})} for i,b,t in J],open('out/handoff.json','w'),indent=1)
open('out/notes.md','w').write("""# Castle Oztroja, map 151/2, round 1

No notes and no findings to answer.

## Drawn
- One floor on level 0, with straight walls for halls and corridors and uneven lines for the rock ring and its two openings.
- The broken traced lines are joined into long runs, each under the id of one traced line it follows. Pillar nooks along the walls are left out.
- The five small rooms are octagons, as the game's map suggests; the rock in their corners is cut off by the slanted sides.

## Moved or left out on purpose
- The ring's outer wall is at the outer side of the sloping bank, not at its foot.
- The feet of the four rock pillars on the ring are not drawn.
- The secret wall across the south hall (door _47n) is drawn with an opening; the game's map leaves it out.
- The idol room's platform edge is drawn; the game's map leaves it out.

## Unsure
- Whether the secret wall should be drawn at all, as it is a stone wall across the full width until it opens.
- The five open ends: the short floor past each is a guess at the direction. The game's map closes the north one.
""")
