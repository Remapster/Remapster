import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The ticket is carried out: all four cave rocks follow the heights, with bare paper inside, and the arena banks have no arrow and no gap. All ways are open and the map matches the game map. What is missing is the line at six short rock ledges on the slopes of the arena, which I overlooked in the earlier reviews; one passage also has solid sides where the other three are dashed."
d["remarks"]={"cartographer:ticket-2026-12-31":"followed: the notch of ledge-12 and ledge-20 is on the low side, and the inside of all four rocks is cut out of floor-1, bare paper without a mark",
"decorator:no-drop-banks":"followed: no arrow on either bank, and ledge-3 and ledge-2 run on without a gap"}
d["coverage"]["H-7"]+="; a short rock ledge at 983-1003,936-939 and one at 1044-1048,919-939 have no line (raised)"
d["coverage"]["H-8"]+="; the rock ledges bowed round 1049,985 and 999,1065 have no line (raised)"
d["coverage"]["H-9"]+="; the short rock ledges at 1000-1003,1109-1128 and 1045-1065,1108-1112 have no line (raised)"
d["coverage"]["J-7"]+=" (raised)"
d["new"]=[
{"role":"cartographer","cell":"H-8/c1","box":[1046,970,1070,1000],"ids":["floor-1"],"severity":"medium","category":"missing",
"title":"Six rock ledges on the slopes of the arena have no line",
"text":"I missed this in the earlier reviews. On the slopes of the arena stand six short rock ledges, which measure.py line on trim L0 shows as sharp steps of 1.5 to 3 yalm, and mg view as upright rock. People cannot walk up there, so each needs a ledge line (W-05); the map shows plain floor. The largest is bowed: at y 985 the ground goes from 5.1 to 6.8 yalm within 2 px, at 1054,976 from 5.4 to 8.2. Its line, to about 1 px: 1061,973, 1056,973, 1049,981, 1049,987, 1054,993, 1061,997, 1068,998. Its like in the west: 987,1075, 992,1074, 999,1067, 998,1062, 993,1055, 987,1051, 980,1050 (4.9 to 6.9 yalm at y 1062). Also in: H-7, 1044,919, 1046,925, 1045,931, 1047,939 (5.1 to 6.8 at y 926), and 983,939, 987,937, 992,939, 997,937, 1003,936 (6.7 to 4.8 at x 992); H-9, 1000,1109, 1002,1118, 1002,1122, 1003,1128 (6.6 to 4.7 at y 1118), and 1045,1112, 1052,1111, 1056,1108, 1061,1110, 1065,1108 (4.8 to 6.6 at x 1055). The points are read off the step picture: check them against the height map, and end each line where the drop falls under half a yalm. Both ends of each stay open, as the ground slopes round them, so they need no arrow. The game map does not draw them."},
{"role":"cartographer","cell":"J-7/a1","box":[1211,855,1245,873],"ids":["floor-6"],"severity":"low","category":"design",
"title":"The passage to 56/3 has solid sides, the other three are dashed",
"text":"The sides of the way past floor-6 are solid, those past floor-3 (G-6), floor-8 (I-9) and floor-11 (F-9) are dashed. All four are the same thing: the brief names a door at each (_1ke here), and the 3D view of the whole zone shows the same rock across the way here as in the north. _1ke is missing in the brief's list of doors, which is probably why compose takes this one for an open cave way. Right: dashed like the others (Z-01, E-02); data-covered=\"yes\" on floor-6 does it."}]
d["changes"]=[
{"id":"F003","status":"fixed","why":"ledge-12 and ledge-20 follow the heights: the low ground at 1113-1118,926-932 (10 to 12 yalm) and its like in G-9 lies outside the outline, and all the rock of 16 to 19 yalm inside. ledge-7 and ledge-15 match theirs."},
{"id":"F004","status":"fixed","why":"The inside of all four rocks is #edd08e, the same bare paper as at wall-7 and wall-8, with no hole or pit mark."},
{"id":"F005","status":"open","why":"Still so: the ground at the foot of ledge-7 (991,878) is #e5c17d as before, where the first drawing had #ddb774, and the other three ledges show no more than the height tone. At the foot of ledge-3 the shadow is there, #dbb472."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of 56/5 (Periqia), regeneration ticket of 2026-12-31

The ticket is carried out: F003 and F004 are fixed, and both new remarks are followed. F005 (shadow, for compose) stays open. New: six rock ledges in the arena without a line (medium), and one passage with solid sides where the other three are dashed (low).

## Routes

- Passage to 56/2 to the north-west decks: G-6, G-7. Open all the way; the steps to both decks can be read.
- Passage to 56/2 to the arena: G-6, G-7, H-7. Open; one walks round the rock at ledge-7 to get down. On the arena's slope I raised the missing ledges.
- Passage to 56/3 to the arena: J-7, I-7, I-8, back up to I-7, H-7. Open; round the rock at ledge-12. The sides of this passage are raised.
- Passage to 56/3 to the east bank and the bridge: J-7, I-7, I-8, H-8. Open; the bank ends at its ledge all round, and the bridge leads over to the west bank and the dead-end cave in G-8.
- Passage to 56/6 to the south-west decks: F-9, G-9. Open; the eastern deck is closed all round, as the heights have it.
- Passage to 56/6 to the arena: F-9, G-9, G-8, G-9, H-9. Open; round the rock at ledge-20.
- Passage to 56/7 to the south-east decks: I-9. Open; both decks have their steps.
- Passage to 56/7 to the arena: I-9, H-9. Open; round the rock at ledge-15.
- West half to east half of the arena: H-7, H-8, H-9. Joined round the pits and under the bridge.

## Tools

- lint: the four free ends (ledge-10, ledge-11, ledge-21, ledge-22) are the sides of the deck steps and right.
- doors: no line at the three passage doors, which are open ways; _jkg lies in the bridge's floor.
- drops: I did not look at each of the 47 listed. The five places I measured are loose rocks, or narrow shelves at a wall. The list does not name the six ledges I raised.
- stops: the unseen walls lie along the banks, the bridge and the pits, where the map has lines. None crosses a way.

## Unsure

- **The six ledges.** The game map does not draw them and people can walk round each. I call them medium because the drop is two to three times what people can climb. Whether the game really stops people there has not been tried.
- **The passages.** Rock shuts them in the 3D view; the data has doors there, so open is right by E-01.
- **The way round the cave rocks.** The heights show an even slope; nobody has tried it in the game.
""")
