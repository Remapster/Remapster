import json
json.dump([{"id":"F009","reply":"fixed","text":"The three pools of the spring cave have the class rm-f-pond. Their outlines and edges are as they were.","changed":["water.spring-west","water.spring-south","water.spring-east"]}],open('out/replies.json','w'),indent=2)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='spring-cave-decor':
        e['text']="The spring cave's three pools and the giant clam are not on the game's map, which leaves the cave out. The pools come from the data's water and the 3D view. The clam is the stencil giant-clam, its foot at (722, 1303), 16 px wide, smaller than the stencil's own size because giant-clam-stencil asks for that. It is not a door."
h.append({"id":"hall-steps-drawn","for":["reviewer"],"applies_to":{"box":[1204,1006,1262,1064]},"text":"Seven stair lines, hall-step-1 to hall-step-7, as hall-steps asks. They follow the step edges in the texture, so they are 4 to 11 px apart, and the upper three are shorter, between the rock banks. The game's map does not draw them."})
h.append({"id":"outcrops-as-outlines","for":["cartographer","reviewer"],"applies_to":{"box":[520,1104,574,1166]},"text":"The dungeon page now says (2026-12-30) that a rock standing free in a cave, from about 10 px across, has a closed outline with bare paper inside. The two tall outcrops of F004 are such rocks: one at about x 523-544, y 1106-1123, the other from about x 544, y 1140-1164, on to about x 570. An outline there means a gap in the floor, which is the cartographer's. Until then the rock stencils outcrop-1 and outcrop-2 stay; once the outlines are drawn, they are to come out."})
json.dump(h,open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write("""# Korroloka Tunnel, map 173/1, regeneration, round 0

- pools-pond-colour and F009: done. The three pools of the spring cave have the pond colour; shapes and edges are unchanged.
- hall-steps: done. Seven thin stair lines where the hall climbs east (J-8), bowed to the east, along the step edges in the texture. The upper three are shorter, between the rock banks.
- giant-clam-stencil: done. The stencil stands with its foot at (722, 1303), 16 px wide, upright. The two old paths are out. It is clear of the pools.
- The ticket (sides of the way past an exit): nothing of mine to change. In the preview the sides are solid at Zeruhn Mines and at the three passages, and fade out.
- Everything else is as it was: the exit label and the two rocks on the tall outcrops.

Unsure of:
- The two tall outcrops in the hall are rock stencils. The dungeon page now asks for a closed outline with bare paper inside for such rocks. That changes the floor, so it is in the handoff for the cartographer.
- The texture shows one more step edge at about x 1267, east of the range hall-steps gives. It is left out.
""")
