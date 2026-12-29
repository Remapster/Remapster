import json
h=[
{"id":"cover-under-98","for":["reviewer","cartographer"],"text":"The cover does not pass: 97.1 % of the trim's target and 96.8 % of the whole floor, where 98 % is asked. What is missing is mostly ground inside or behind the solid cliff rocks (kabuse_*). On this map the data has no reach test (frame.json: reach off), so 'the data says players reach it' in the cover says nothing. I left the rocks standing: without them the pictures would show open ground where a cliff is. I did not mark the ground as not floor, since the style guide does not list it."},
{"id":"west-end","for":["cartographer","reviewer"],"text":"West of the neck of Skyrend the data has more ground, which the game map does not draw. Rocks stand on it, and it ends at the straight edge of the data. Not proven whether players get there. Compare with the original's drawing before you change it.","applies_to":{"box":[56,244,92,267]}},
{"id":"east-valley","for":["cartographer","reviewer"],"text":"East of J-9 a way goes down into a small valley, where the game map draws water. The texture shows grass and rock there and the brief lists no water. Not proven whether players get there. Cliff rocks hide parts of its floor.","applies_to":{"box":[312,256,368,288]}},
{"id":"p25-no-bridge","for":["cartographer","reviewer"],"text":"Piece P25 of the brief is no bridge. Two pieces of ground overlap here; the upper one is the slope of the way, and it shows. The lower one is buried under it. Draw one way, no dashed walls.","applies_to":{"box":[307.5,265,320,279]}},
{"id":"buried-scraps","for":["cartographer","reviewer"],"text":"Straight-edged scraps of ground under or behind the cliffs, apart from the main floor in the data: draw no floor for them. Also at boxes [144,272,152,288], [160,280,168,285], [192,323,200,328], [340,168,344,176] and [344,192,360,197].","applies_to":{"box":[168,296,184,304]}},
{"id":"skyrend-stones","for":["cartographer","reviewer"],"text":"The round shapes on Skyrend are standing stones, and at (119, 242) a stone platform with stones round it (piece P64). They stay in the picture; the floor hidden there is only what they stand on.","applies_to":{"box":[114,236,133,254]}},
{"id":"gates-gone","for":["cartographer","reviewer"],"text":"The three gates of the original (rows 17 to 19 of the brief's table) are gone, with the ground of their passages. I removed the three cuts made for them. The exits are to be closed."},
{"id":"removed-shapes","for":["reviewer"],"text":"The trim removes trees, tree clumps on the terraces of G-13 and G-14 and at the west and east ends, nests in the crowns, two rocks in the neck west of Skyrend, and the rock over eight small caves. It removes no shape the game map draws, as far as I see."}]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Surveyor's report, 254/0 (Abyssea - Grauberg), r0

**The cover does not pass.** The trim shows 97.1 % of its target (96.96 % with the original's trim) and 96.8 % of the whole floor. 98 % is asked.

## The trim

One trim, `field`, taken over from the original (89/0). Changed:

- **Trees:** the tree clumps `_bk_ha_st1` are dropped too. They hid parts of the terraces in G-13 and G-14.
- **Rocks at the neck west of Skyrend:** the original's two object ids belong to other objects in this zone. They now name `0:2753` and `0:5476`, the rocks that hid the neck here. I chose them by place, not by comparing with the original.
- **Gates:** the three cuts for the gates to other zones are removed; the gates are gone.
- **J-9:** the upper piece P25 is added to the target. It is the slope of the way, not a bridge.

The eight cuts over small caves stay as they were. The wall lines were traced again: 1099 lines, 1096 before.

## Why the cover fails

Most of the missing floor is ground inside or behind solid cliff rocks, and a piece of ground buried under the slope at J-9. This data has no reach test, so all such ground counts as walked on.

Dropping the rocks would raise the number, but the pictures would then show open ground in place of cliffs. Marking the ground as not floor would raise it too, but the style guide does not list such ground. I did neither.

## Unsure

- Whether players reach the ground west of the neck of Skyrend, and the valley east of J-9. The game map draws neither as land.
- Whether some rocks on the terraces of G-13 and G-14 have a narrow way behind them. In the 3D views I took they look solid.
- The two rocks in the neck, as said above.

## Remarks and findings

None this round.
''')
