import json,re
d=re.search(r'id="wall-109"[^>]* d="([^"]*)"',open('maps/1/drawing.svg').read()).group(1)
pts=[p for p in re.findall(r'[\d.]+,[\d.]+',d) if 1300<float(p.split(',')[0]) and 1070<float(p.split(',')[1])<1130]
print(pts)
new=[
{"map":"44/2","role":"cartographer","cell":"J-9","box":[1312,1078,1358,1112],"ids":["wall-58"],"severity":"low","category":"correctness",
"title":"The islet off the east shore is part of the coast, on 44/1 it stands free",
"text":"My finding F001 had this wrong: I told you to join the old islet wall-69 to the coast, as 44/1 had it then. 44/1 has since been put right, and there the islet stands free, as the data shows it: a narrow strip of water lies between it and the shore. Take the hook at 1319-1337, 1085-1101 out of wall-58, so that the shore runs here as on 44/1: "+" ".join(pts)+". Draw the islet again as a closed rm-s-wall with data-unreached=\"1\"; on 44/1 it is M1319,1089 L1323,1086 L1330,1084 L1334,1086 L1336,1091 L1334,1096 L1328,1099 L1322,1098 L1318,1094 Z. The decorator then brings water.sea to the new line."},
{"map":"44/2","role":"decorator","cell":"I-8","box":[1066,1055,1160,1120],"ids":["mountain.north-east","mountain.east"],"severity":"low","category":"design",
"title":"The east end of the range is two small hills, on 44/1 one mountain",
"text":"One landmark has one drawing on both maps (Z-01). East of the main mountain, 44/1 has one mountain stencil, mirrored, at x 1068, y 1055.5, 90 by 60, beside a main one of 120 by 80 at 948,1032. Here the main one is 132 wide and two hill stencils follow it. The game map draws a ridge of joined peaks there. With the main mountain at the size of 44/1 there is room for the same second mountain; put it in place of mountain.north-east and mountain.east."},
]
ch=[
("F001","fixed","The coast has the shape of 44/1 and the game map all round; the headland, the west spit and both southern straits are back. The islet in the east is a new finding, as my text here was wrong about it."),
("F002","fixed","Both water shapes end at the new coast, no water lies on land, and the sea fades past both mouths."),
("F003","fixed","The palms stand in the same groups as on 44/1 and the game map, clear of the shore, and the main peak is at about x 1012. The ridge east of it is a new finding."),
("F004","fixed","All eight islets have the lighter line, and look as on 44/2."),
("F005","fixed","The sixteen outlines are gone and the floor is whole, as on 44/2. Whether the boulders stop a player is still open and is in the report."),
("F006","open","The water reaches farther out, but it still thins inside both mouths and is darker again beyond them: a crossbar in the north at y 690, and in the west a loose patch at 600,1150. 44/2 shows that this can be done without a change in compose. There the decorator lets the shore go on for a short piece past each end, fading, and the water keeps its colour through the north mouth. Its lines run from 960,745 by 949,741 to 940,735, from 1087,745 by 1098,741 to 1107,735, from 648,1154 by 644,1143 to 638,1135 and from 647,1207 by 642,1217 to 638,1227. Do the same here, and end the water as there, at about y 646 and x 584, with its sides starting at the ends of these lines."),
("F007","open","Nothing has changed: both titles say Map #1 and frame.json still has remapster_map 1 for both. It is for the editors to say whether that is meant."),
]
json.dump({"format":"remapster-review-delta/1","summary":"44/1 and 44/2 now read as one island drawn by one hand: coast, islet lines, floor and palms agree with each other and with the game map. Left are small differences: one islet in the east, the east end of the mountain range and the sea at the mouths of 44/1. Both titles still say Map #1, which is for the editors.","new":new,"changes":[{"id":a,"status":b,"why":c} for a,b,c in ch]},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone review r1, zone 44

44/1 and 44/2 are the same island at two places in the zone, with the same game map and no passage between them. After this round their coast, islet lines, floor and palms agree. Five of the seven findings are fixed.

Still open: the sea at the mouths of 44/1 (F006, low) and the title "Map #1" on both maps (F007, for the editors). There are two new low findings on 44/2: an islet in the east, and the east end of the mountain range. Nothing medium is left for a role, so these may stay for the pull request.

## My mistake

In F001 I told the cartographer of 44/2 to join the eastern islet to the coast, as 44/1 had it. The data shows it free, and 44/1 has been put right since. So the two maps now differ there because of my text.

## Unsure

- **Rocks**: sixteen boulders are drawn on neither map now. The walkable floor has no hole at the seven I checked, but the cartographer found that their sides rise 1.5 to 4 yalm, more than people can climb, and the surveyor writes that people walk round them. Nobody has checked it in the game. If they stop a player, both maps need them.
- **Map #1 on both titles**: perhaps meant, as `frame.json` gives both maps number 1 in Remapster.
- **The sea at the mouths of 44/1**: I think the short shore lines of 44/2 make the difference, as that is what the two maps have otherwise there. I did not try it.
- **Not raised**: the covered ways are a little longer on 44/1 than on 44/2, single palms stand up to about 30 px apart, and 44/2 has one small extra hill where the 3D view has a small peak.
""")
