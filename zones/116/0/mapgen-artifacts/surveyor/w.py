import json
json.dump([
{"id":"towers-opened","for":["cartographer","decorator","reviewer"],"text":"The game map draws three towers, at (244,108), (332,236) and (308,348). The trims cut them 1.25 yalm above the ground, because each holds a round room at field height with a doorway and the top of a stairway. The white ring in the texture is the solid tower wall, with its buttresses. The towers are landmarks: the decorator may still show them, as long as the room and its doorway stay readable."},
{"id":"tower-stairs","for":["cartographer","reviewer"],"text":"From each tower room a stairway drops about 11 yalms under the field to the exit to the Horutoto Ruins: north from the north tower, east from the east tower, south from the south tower. The field trim keeps the ground over it; the stairs trim shows it, box (243,100)-(245,108), (332,235)-(340,237) and (307,348)-(309,356). Use the stairs trim only inside these boxes: its other lines are stray (about 1,000 short ones). The long side walls of the stairways have no wall line there in any setting tried: draw them along the edge of the stairs in the texture, straight, 1.6 map units apart, narrower for the part nearest the room."},
{"id":"tower-pieces-l1","for":["cartographer","reviewer"],"text":"Pieces P1, P2 and P3 of level 1 in the brief are no bridges. They are the open ground and the tower's buttress over the stairs. The trims mark the buttresses and the sloping housing of the stairs inside the room as no floor."},
{"id":"windurst-gate","for":["cartographer","reviewer"],"text":"The gate to Windurst Woods is a vaulted tunnel, bent once, from (232,360) to (222.5,362). Its vault and the treetops over it are cut away in the field trim. The two round gate towers at its mouth stay.","applies_to":{"box":[222,356,235,364]}},
{"id":"trees-removed","for":["decorator","reviewer"],"text":"All trees, palms and grass are dropped, since they hid about 5% of the floor. Where they stand shows in the untrimmed picture."},
{"id":"land-behind-ponds","for":["cartographer","reviewer"],"text":"Two pieces of flat ground with standing stones lie behind small ponds, at (200,304)-(216,320) and (208,320)-(224,336). The data says nobody reaches them, and they end straight where the data ends. The trims leave them in view. The brief lists the first as part of its floor no path reaches.","applies_to":{"box":[200,300,228,336]}},
{"id":"far-cliffs","for":["cartographer","reviewer"],"text":"The bands of cliff north and east of the field are a backdrop far from the floor. They hide nothing and stay in the pictures; the game map does not draw them."}
],open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Survey of 116/0, East Sarutabaruta, round r0

The cover passes: field 100%, stairs 98.9%, all floor 100%. No patch of floor is left unseen.

## Trims

- **field**: the whole open land. Trees, palms and grass are dropped (they hid about 5% of the floor). The three towers are cut 1.25 yalm above the ground, so that the round room in each, its doorway and the top of its stairs show. The vault of the gate tunnel to Windurst Woods is cut. Rivers, lake, the three wooden bridges and the rocks are untouched.
- **stairs**: the three stairways from the tower rooms down to the Horutoto Ruins. They run under ground people walk on, so they need a trim of their own. Its wall lines are weak: the side walls of the stairs are only partly traced, and there are about 1,000 stray lines elsewhere. I tried `city_shortest_line_yalm` 6 and 8, which lost real stair walls, and `city_deepest_line_yalm` 5, 14 and 20, which did not help, so the defaults stay. The handoff tells the cartographer.

## Taken out of the count

About 25 square map units: the buttresses of the towers and the housing over the stairs in each room. The data calls them walkable. They are sloping stone against or inside the tower.

## Remarks and findings

None this round.

## Unsure

- Whether nobody can step on the foot of a tower buttress. I judged by shape, not in the game.
- Whether the maps should show the tower rooms open or as closed landmarks. The rule that all walkable floor shows decided for open.
- The two pieces of ground behind the ponds near (208,312) and (216,328) stay in view, though nobody reaches them.
""")
