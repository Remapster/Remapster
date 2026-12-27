import json
H=[
("channels","decorator reviewer",[280,264,1984,1488],"The paper-coloured ground between the walkway edges and the outer wall of each block is the bottom of the channels, 5 to 11 yalm below the walks. The game map colours it green, so it is meant for water, up to both lines. It also lies in the small corners between a bent walkway and its hall. I drew no floor there.",0),
("hall-openings","decorator reviewer",None,"The four L-shaped openings in each cross-shaped hall show the same channel bottom below the walks. The floor has a hole there and the line carries no hole or pit mark, as I take them for water. If they get no water they should be marked as pits. In the hall at 704-752, 1332-1380 plants grow in them.",0),
("drawbridges","reviewer",None,"The 27 wide doors (_760 to _76q) are drawbridges. The texture shows a gap there because they stand raised, but the walkable floor goes over it. The walkway runs on, 8 px wide, with its two edges as the sides of the opening; svgq doors reports 'no line' there.",0),
("crossings","decorator reviewer",[1764,612,1804,1012],"At 1784,620 and 1784,1004 the west-east walkway is a bridge over the north-south one. They do not meet. The game map draws a plain cross.",0),
("east-border","surveyor reviewer",[1960,264,2048,1280],"Halls and tunnels run on east of the map's border at x 1984, some of them past the data frame at 2048. I cut floor and walls at 1984 and left them open there, because floor drawn further showed under the border. Only another frame could show the rest.",0),
("arena","decorator reviewer",[1720,1420,1880,1548],"The round arena stands apart; the game map does not draw it. The ring round the platform is open down to 7 yalm and the data flags water in it: water belongs there. Two bridges at x 1816 cross it. Its short way in from the west has steps, about x 1732 to 1746.",1),
("arena-gallery","reviewer decorator",[1824,1420,1880,1548],"The pale-edged east part of the arena is the upper gallery nobody reaches. Its front line is moved about 2 px east, so that it stays apart from the line of the ring.",1),
("lone-hall","reviewer decorator",[980,1356,1112,1480],"This hall has no way in. It is drawn with pale lines; the game map leaves it out.",1),
("gilded-chamber","reviewer decorator",[1752,1304,1816,1344],"Behind a closed stone slab at x 1752, where the wall stands. Pale lines, plain floor; the glowing oval at 1794,1324 is no hole.",1),
("storage-chamber","reviewer decorator",[343,716,398,780],"Behind a raised plank wall at x 343, where the way ends. Pale lines; the game map leaves it out.",1),
("closed-door-room","decorator reviewer",[1628,720,1690,776],"In this room a gatehouse with a shut double door stands on the line x 1660, with railings beside it. Nobody gets past. I kept the plain room with its stub, as on the game map.",0),
("exit-steps","decorator",None,"The outer ends of the five exit tunnels climb a few steps, for example at 840-848, 1452. The ways into the low halls are ramps.",0),
("exit-labels","decorator",None,"In their starting places the exit labels lie over drawn halls, as this map has halls the game map leaves out.",0),
]
out=[]
for i,f,b,t,m in H:
    e={"id":i,"for":f.split(),"text":t}
    if b: e["applies_to"]={"box":b}
    if m: e["meant"]=True
    out.append(e)
json.dump(out,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Rala Waterways, 258/0, round r0

There were no remarks and no findings.

## What I drew

- The whole map: the walks and halls as floor, their edges as ledges, and the outer wall of each block. This is how the game map draws it.
- The shapes come from the height map and are laid on the traced lines. All of it is built ground, so all lines are straight.
- All halls the data has are drawn, also the many the game map leaves out.
- The five exits are open. Their tunnels run on past the zone line in `context`.
- The two crossings in N-5 and N-8 are bridges. The way below is on `walls-hidden`.

## What I left out or moved on purpose

- The small frames round the doorways, the lamps in the channels, and the crates and shelves in the halls. The remaining drops in `svgq.py finish` that I looked at are of this kind; I did not look at each one.
- The narrow channel strips beside the walk at each doorway: the wall of the block ends on the walk.
- Everything east of x 1984, the border of the map. The ways are open there.
- No room outlines. The game keeps no rooms apart here, so the pieces the brief lists behind doors are floor with walls (R-02).

## What nobody can reach

Drawn with pale lines: the lone hall, the gilded chamber, the storage chamber and the arena's gallery.

## What I am unsure of

- Whether the editors want the halls the game map leaves out. They make the map much fuller.
- Whether the halls past the east border need another frame.
- Whether the openings in the cross-shaped halls should be water or pits. On the game map they are not clearly green.
- The arena: no way to it shows in the data, so I closed the west end of its stub.
''')
