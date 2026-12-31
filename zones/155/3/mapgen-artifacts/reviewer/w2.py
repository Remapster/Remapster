import json
ids=["wall-t325bb","wall-t9aa8d","wall-te20b1","wall-t7f1bb","wall-td6554","wall-t6017d"]
d={"format":"remapster-review-delta/1",
"summary":"The map is its approved original plus the three corridors with stairs and small rooms that only this zone has, and they match the data. The doorways are now narrower than their corridors, so F001 is fixed. One blemish is left, for compose: the gaps come out 3 px wide, half the width of the doors.",
"remarks":{},
"coverage":{
"S1":"North corridor and room match the height and texture maps; walls join, both flights lie on the slopes. The doorway is narrowed now, but to 3 px, see the finding. Place 4: the height map shows only small rings high over the hall's floor, the hanging cages, so nothing is drawn, rightly. The drop of 1.1 yalm in the room is a low rim along the wall, under 10 px wide, which needs no line (W-05).",
"S2":"South corridor and room match the data; walls join, both flights lie on the slopes. Doorway narrowed to 3 px, see the finding. The tall step at (901, 1312) is a thin arch with floor at 44 yalm on both sides. The heap in the hall near (896, 1213), up to 2.4 yalm high and about 10 px across, is at no listed place and is left out as on the original.",
"S3":"East corridor and room match the data; walls join, both flights lie on the slopes. Doorway narrowed to 3 px, see the finding. The low rim in the room needs no line (W-05).",
"whole":"Same as the original but for the three new rooms with their corridors; the texture map and the walkable floor show nothing else new. The game map shows none of the three. The other six short corridor ends stay pale. Both passages are open, the four red arrows are the original's. The map has no exits and no names to check."},
"new":[{"role":"compose","cell":"I-7/b1","box":[1112,848,1128,860],"ids":ids,
"severity":"low","category":"correctness","title":"The three new doorways are half as wide as their doors",
"text":"Door _mbq is 4.0 yalm wide, 6.4 px. drawing.svg leaves 6 px between wall-t9aa8d, which ends at (1117, 854), and wall-t325bb, which starts at (1123, 854). In map.svg the ends stand at x 1118.5 and 1121.5, so each is 1.5 px (half the line's width) longer than drawn and only 3 px stay open. At zoom 1 the gap is hard to see. R-06 of the dungeon page wants the true width: right would be wall ends that stop square at the drawn points, with 6 px open. Also in: I-9 at (1194, 1184), door _mbs, wall-t7f1bb and wall-te20b1; G-10 at (864, 1258), door _mbr, wall-td6554 and wall-t6017d."}],
"changes":[{"id":"F001","status":"fixed","why":"map.svg now keeps the short wall pieces on both sides of all three doors, so the doorways are narrower than their corridors. That the gap is now 3 px instead of 6 is a new, smaller fault with a finding of its own."}]}
json.dump(d,open("out/review-delta.json","w"),indent=1)
open("out/report.md","w").write("""# Review r0 of 155/3, Castle Zvahl Keep [S]

The new corridors, stairs and rooms match the data, and the rest is as on the original. F001 is fixed: the three doorways are now narrower than their corridors. One new low finding, for compose: their gaps are 3 px wide, while the doors are about 6 px.

## Routes

- From the passage to 155/4 (G-7) down the west stairs to the main hall (G-8, H-8), over a ledge by its red arrow into the sunken cross and out by the passage to 155/2 (I-8): clear.
- From the main hall north to the north-east hall (H-7, I-7), through door _mbq and down the stairs to the north room (I-6, H-6): the way reads, the doorway is very narrow (finding).
- From the main hall east to the south-east hall (I-9), through door _mbs to the east room (J-9): the same.
- From the main hall south to the south-west hall (G-9, G-10), through door _mbr to the south room (G-10): the same.

## Unsure of

- **Do the three doors open?** The openings rest on the brief's door list and on the floor behind them. The 3D view from the hall at _mbq does not settle it, and the last run saw a wall panel in all three doorways. Somebody who can visit the zone should try them.
- **Tone of the new rooms.** Their floor lies about 8 yalm below the halls but has the same tone. The last run put this down to mapgen's own steps of tone; I did not measure it again. The stairs show the way down, so it is no finding.
- **Rooms or halls?** The new rooms lie behind doors, but rooms.geojson is empty. They are drawn as floor with walls, which fits R-02.
- **F001** was still open in findings.json, though the message lists no open findings. I gave it its word.
""")
