import json
p="out/review-delta.json"; d=json.load(open(p))
d["summary"]="The hall is right: one closed, unbroken floor on the rim of the data, with a thin diamond in its middle. The east platform is real floor out of reach and is drawn pale. No fault for a role was found; one question for the editors is open, the west platform that the map leaves out."
d["new"]=[{"role":"data","cell":"C-8/b3","box":[64,730,455,1320],"ids":[],"severity":"low","category":"missing",
"title":"The west platform with the red door is not on the map",
"text":"For the editors to decide. West of the hall the pictures show a platform with broad steps up to a red door, at x 64 to 455, y 730 to 1320. The height map has its ground at about -392 to -387 yalm, and a gap about 76 px wide with a drop parts it from the hall. The east platform, also out of reach, is drawn pale (F-03); the west one is left out because the data has floor only in patches under its steps (F-04). So the map shows the plain side and not the side with the red door. If it is to show, right would be a pale outline like the east platform's, with the steps as thin stair lines. If F-04 decides, the map is complete as it is. Handoff west-platform-left-out asks the same. Also in: A-7, B-7, C-7, A-8, B-8, D-8, A-9, B-9, C-9, A-10, B-10."}]
json.dump(d,open(p,"w"),indent=1,ensure_ascii=False)
open("out/report.md","w").write("""# Review r0 of map 277/102, Ra'Kaznar Turris

No fault for the surveyor, cartographer or decorator. One low question for the editors: the west platform.

## Routes

The brief lists no exit and no passage, so the walk starts on the largest floor.

- Hall centre to the north tip, by H-8, H-7, H-6, H-5: open all the way. The diamond lines are thin and brown and read as a pattern. Cleared up: the opening in the pictures is covered by walkable floor at -394.4.
- Hall centre to the south tip, by H-8, H-9, H-10, H-11: the same; the sunken diamond is covered by level floor.
- Hall centre to the west tip, by G-8, F-8, E-8, D-8: open, ends at a closed edge over a drop. Raised: the platform with the red door beyond the gap is not on the map.
- Hall centre to the east tip, by I-8, J-8, K-8, L-8: open, ends at a closed edge over a drop. The bridge above the gap is raised in the data and is not drawn.
- Hall to the east platform, by L-8, M-8, N-8, O-8: no way across, and the pale lines say so. Its wings (N-6, O-6, N-10, O-10) are flat floor at -391.95 by the height map.

## Tools

- lint: the two loose ends of ledge-2 at x 1984 are where the ground runs on past the frame.
- drops: the 17 beside walked floor were judged by the handoffs and the walkable floor. The tallest are rims inside the hall that people walk across.
- reach: both parts it names are meant; the reasons hold.
- doors, labels, leaders, decor-check: nothing.

## Unsure

- Should the west platform show? The editors decide.
- Does the raised bridge come down in the game, and do people cross it then? If so, the east tip has to open and the east platform is no longer out of reach.
- That people can stand in the middle of the hall rests on the walkable floor alone; no picture shows anything solid there.
- The map has no way in or out, because the data gives none. Nothing here says how people arrive.
- The east platform runs on past the frame, so its door is not on the map.
""")
