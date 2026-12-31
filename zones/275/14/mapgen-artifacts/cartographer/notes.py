import json
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='ends-to-map-0']
h.append({"id":"lift-shaft","for":["decorator","reviewer"],"applies_to":{"box":[807,839,977,1009]},"meant":True,
"text":"The brown square (wall-1, data-pit) is the open lift shaft, drawn as the remark lift-shaft-pit asks. The corridors at (892, 999) and (967, 924) end at its edge, with the line across them on purpose: they are no passages to 275/0, though brief.md lists them as such. No lift, platform, name or arrow there. This replaces the handoff ends-to-map-0 and, for these two ends, the surveyor's corridor-ends. The game map does not show the shaft."})
h.append({"id":"hall-piers","for":["decorator","reviewer"],"applies_to":{"box":[1063,1095,1169,1265]},
"text":"The shallow points in the north and south wall of the middle hall, tips at (1116, 1110) and (1116, 1250), are solid piers, drawn as the remark wall-blocks-in-halls asks. The doorways beside them are unchanged."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Outer Ra'Kaznar [U1], 275/14: cartographer, r0

A run for a regeneration ticket: two remarks, no open findings. All else in the drawing is as it was.

- **wall-blocks-in-halls**: done. The north and south walls of the middle hall each have one shallow point into the hall, 32 px wide at the wall and 13 px deep, tips at (1116, 1110) and (1116, 1250). The floor follows. The doorways are unchanged. A 3D picture shows the north pier; the floor data has a barrier at both.
- **lift-shaft-pit**: done. One closed square, x 817 to 967, y 849 to 999, is the pit (wall-1), which compose fills brown. Its south and east edges close the two corridors. floor-2 and floor-5 are gone. The handoff ends-to-map-0 is taken out, and lift-shaft stands in its place.

Four ways to other maps stay open: 275/12, 275/13, 275/15 and 275/16.

Left out on purpose, as before: the sunken crosses (people walk over them), the bench ends behind the walls, lamps, posts and door frames, and the small triangles in the corners of the diamond halls.

Unsure of:

- The 3D pictures from the two corridor ends show a closed panel across each, so the shaft itself was not seen from there. Its place and size are those of the remark, which rests on a try in the game.
- brief.md still lists the two ends as passages to 275/0, so a later run could open them again.
- The door frames narrow the way by about 1 yalm on each side. That is not drawn.
""")
