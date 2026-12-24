import json
h=[
{"id":"crag-of-mea","for":["cartographer","decorator","reviewer"],"text":"The game map draws the Crag of Mea here. The trim cuts its body 3 yalms over the ground, because it overhangs about 150 square map units of floor people walk on. The square hole, the four corner holes and the long north arm are where it stands on the ground. The landmark itself must still be drawn, as the game map draws it. The three round platforms with a ramp (west, east, south) are its warps; the small rings and dots are posts.","applies_to":{"box":[271,146,313,201]}},
{"id":"tunnel-shakrami","for":["cartographer","reviewer"],"text":"Covered way through rock to the exit to the Maze of Shakrami. Its roof is cut so that the floor shows. The mouth is at about (345.5, 150). The rectangular bite in the cliff round the mouth, x 345 to 348, y 146 to 150, comes from the cut and is no real edge.","applies_to":{"box":[344,135,360,151]}},
{"id":"tunnel-west","for":["cartographer","reviewer"],"text":"A covered way through rock that ends blind in the data, with no exit listed. Players reach it, so it is floor. The game map does not draw it. Its mouth is at about (166.5, 169.5). The rectangular bite in the cliff round the mouth, x 163 to 167, y 169 to 174.5, comes from the cut and is no real edge.","applies_to":{"box":[154,168,168,177]}},
{"id":"road-lines","for":["cartographer"],"text":"The wall lines that run along the pale winding road through the middle of the canyon follow the road the game map draws as a light line. I did not check whether there is a drop beside it: check the heights before you keep any of them as a ledge.","applies_to":{"box":[208,144,256,264]}},
{"id":"far-cliff-strips","for":["cartographer","reviewer"],"text":"The thin strips of ground at the south-west, at (178 to 215, 290 to 326) and (226 to 246, 360 to 392), are parts of far cliffs (meshes back_4_m, back_5_m) that no player reaches. They are no paths.","applies_to":{"box":[176,288,248,394]}}]
json.dump(h,open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Surveyor's report: Tahrongi Canyon, 117/0, r0

## The trim

One trim, `canyon`. The map has one level of floor and is mostly open to the sky.
It passed the cover with nothing removed (98.85%). Three things still hid real floor, so I cut them 3 yalms over the ground:

- **The tunnel to the Maze of Shakrami**, north-east: its rock roof hid the whole way to the exit.
- **A small tunnel at the west end**: the same. It ends blind, and the game map does not draw it.
- **The Crag of Mea**: its body overhangs floor people walk on. What stays is where it stands on the ground.

The cover is now 99.87%, and "Floor no picture shows" is empty. What is still hidden is small: ground under trees and rocks.
Each tunnel has two boxes, and the crag has two, so that the cuts take as little of the cliffs beside them as possible.

The settings for wall lines are the defaults; I tried no others.

## Remarks and findings

None this round.

## Unsure

- The crag: its shape from above is no longer in the pictures. The drawing should take it from the game map.
- The west tunnel: the data lists no exit there, and I do not know what it is for.
- The cuts leave a rectangular bite in the cliff at each tunnel mouth. A `cut` takes only boxes, so I could not follow the rock.
- Some wall lines run along the road in the middle. I did not check whether there is a drop beside it.
""")
