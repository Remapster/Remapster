import json
H=json.load(open('out/handoff.json')); by={h['id']:h for h in H}
by['lava-cracks-as-pits']['text']="The lava cracks, brown ridges on the game map, are drawn as pits (data-pit): several yalms deep, no floor to walk on in them. They are 12 to 13 px wide, wider than in the game, as W-12 asks. The seven gaps, each about 17 px wide, are the crossings at the doors (824, 756), (1016, 980), (1112, 1076), (728, 1140), (824, 1204), (968, 1252) and (920, 1364). A ledge that runs into a crack ends on its line and goes on behind it as a piece of its own, such as ledge-5 and ledge-5.1."
by['climbed-terraces-north']['for']=['decorator','reviewer']
by['climbed-terraces-north']['text']="No path in the data reaches the terraces between the high north-west and the low middle, but the game's climbing markers stand at their edges: (907, 795), (814, 903), (852, 935), (879, 967), (951, 887), (980, 824). I take it that players climb there, so their lines keep full strength (F-03 not used). For the decorator: each of these is a climb (E-10)."
by['climbed-canyon']['for']=['decorator','reviewer']
by['climbed-canyon']['text']="The low strip in the south-east is reached only by climbing too, at the markers (1165, 1371) and (1194, 1344). Its lines keep full strength. For the decorator: both are climbs (E-10)."
p=by['unreached-plateau']; p['for']=['decorator','reviewer']
p['text']="High ground, more than 8 yalms over the field round it, with no path and no climbing marker. It has a full outline and bare paper inside (F-05), no floor; its lines were pale before. The game map tints it like the field."
i=H.index(by['north-west-spur'])
H[i:i+1]=[
{"applies_to":{"box":[576,560,696,664]},"for":["decorator","reviewer"],"id":"arena","meant":True,"text":"The arena of Achuka, drawn by the remark arena-drawn: ordinary floor and natural walls at full strength, closed off from the way by a wall line at the rockfall. That no path reaches it is meant. The game map does not show it. No arrow and no exit at either rockfall line."},
{"applies_to":{"box":[668,660,692,696]},"for":["decorator","reviewer"],"id":"arena-way","meant":True,"text":"The way to the arena, closed at both ends by a wall line where the rockfalls lie, by the remark arena-drawn. It no longer fades out. No arrow, no exit label."}]
H.append({"applies_to":{"box":[716,744,1124,1376]},"for":["editor","decorator","reviewer"],"id":"crossings-rieves","text":"At each of the seven crossings of the lava cracks the data has a pair of doors and a marker rieve_colonization: (824, 756), (1016, 980), (1112, 1076), (728, 1140), (824, 1204), (968, 1252), (920, 1364). I take them for colonization rieves, which close the crossing for a time. The ways are drawn open (E-01). Not tried in the game. For the editor: should they get a marker?"})
H.append({"applies_to":{"box":[600,1270,1380,1345]},"for":["editor","reviewer"],"id":"doors-in-the-open","text":"Two more doors stand on open ways with no wall: _7de at (609, 1334), in the mouth of the way to Woh Gates, and _7df at (1368, 1284), beside the marker waypoint_fs. The pictures show nothing there and I could not tell what they are. Both ways are drawn open."})
json.dump(H,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F001","reply":"fixed","text":"wall-t6a39b and wall-t791ac now share the end point (1408, 957) and run on without a step. The edge of the floor follows them.","changed":["wall-t6a39b","wall-t791ac","floor-1"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Cartographer's report, map 265/0 Morimar Basalt Fields, r0

A run for a regeneration ticket. I went on from the last drawing and changed four things.

## Changed

- **arena-drawn**: the arena of Achuka is drawn with the outline of the remark, floor and natural wall at full strength. The way to it is ordinary floor with its two sides, and nothing fades out. A wall line closes it at each rockfall, y 693 and y 663. No arrow and no exit.
- **F001**: the two walls of the eastern way share one end point, (1408, 957). The step is gone.
- **Lava cracks**: all 27 are now 12 to 13 px wide, as W-12 asks since 2026-12-29; they were about 8 px. The seven crossings kept their openings. Ledges that meet a crack end on its line, so some ledges are now two or three pieces.
- **Plateau in the east**, (1186, 1098) to (1260, 1152): raised ground nobody can get onto, so it has a full outline and bare paper inside (F-05). It was floor with pale lines.

## Not mine

- The trees of the ticket (tree-bare) are the decorator's. The mounds with burrow doors are on 105.
- F002, the missing shadows, is for compose.

## Checks

- `reach`: both exits are reached. The parts it reports are the climbed terraces and canyon, the arena and its way, all marked as meant.
- `lint`: the same ten loose ends as before, two at each of the five ramps.
- `doors`: every crossing is open. "No line" stands where no line crosses a door.
- `drops`: 126 beside walked floor with no line, the tallest 5.9 yalms. I did not go through that list again.
- `stops`: apart from ends of six lines, up to 9 px long, all unseen walls with no line near lie round ponds or big rocks. They got no line.

## Unsure

- **Crossings**: I take the doors there for colonization rieves, from the markers. Not tried in the game.
- **Two doors in the open**, _7de and _7df: I could not tell what they are.
- **Climbed terraces and canyon**: at full strength because of the climbing markers only.
- **Plateau**: the game map tints it like the field. I went by the heights and the rule.
""")
