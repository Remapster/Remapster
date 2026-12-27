import json
d={"format":"remapster-review-delta/1",
"summary":"The map is its approved original plus the three corridors, stairs and small rooms that only this zone has. They sit where the height and texture maps show them, and nothing else changed. One fault is left, for compose: the three new doorways come out as wide as their corridors.",
"remarks":{},
"coverage":{
"S1":"North corridor and room match the data; walls join. Both flights lie on the sloping stretches (52 to 48 and 48 to 44 yalm). The doorway is open but too wide, see the finding. Place 4: the cages hang from the ceiling over walked floor, so nothing is drawn, rightly. Drops flagged by the tool here are thin wall ledges.",
"S2":"South corridor and room match the data; walls join and both flights lie on the slopes. Doorway open but too wide, see the finding. The 8.9 yalm drop flagged at (901, 1312) is an arch over the way, no drop. The stone pile in the hall is clutter, not at a listed place, and rightly has no line.",
"S3":"East corridor and room match the data; walls join and both flights lie on the slopes. Doorway open but too wide, see the finding. The 7.4 yalm drop flagged at (1248, 1147) is an arch over the way, no drop.",
"whole":"Same as the original but for the three new rooms with their corridors. The game map shows none of them, the texture map all three. The other six short corridor ends stay pale as on the original. Both passages are open; the map has no exits, so no arrows or names to check."},
"new":[{"role":"compose","cell":"I-7/b1","box":[1112,848,1128,860],"ids":["wall-t325bb","wall-t9aa8d","wall-te20b1","wall-t7f1bb","wall-td6554","wall-t6017d"],
"severity":"medium","category":"correctness","title":"The three new doorways are as wide as their corridors",
"text":"Door _mbq is 4.0 yalm wide, about 6 px, and drawing.svg narrows the doorway to that with a 3 px piece of wall on each side: wall-t325bb starts at (1123, 854), wall-t9aa8d at (1117, 854). In map.svg both pieces are gone and the opening is the full 12 px of the corridor. Rule R-06 of the dungeon page wants the doorway at its true width. Right would be the two short pieces kept, with a 6 px gap between them. They were probably cut as line ends that are too long (W-04). Also in: J-9 and I-9 at (1194, 1184), door _mbs, wall-te20b1 and wall-t7f1bb; G-10 at (864, 1258), door _mbr, wall-td6554 and wall-t6017d."}],
"changes":[]}
json.dump(d,open("out/review-delta.json","w"),indent=1)
open("out/report.md","w").write("""# Review r0 of 155/3, Castle Zvahl Keep [S]

The new corridors, stairs and rooms match the data. One finding, for compose: the three new doorways are drawn as wide as their corridors.

Unsure of:

- **Do the three doors open?** In the 3D views a wall panel fills the doorways _mbq, _mbr and _mbs (_mbq seen from both sides, the others from the hall). The openings rest on the brief's door list and on the floor behind them. Somebody who can visit the zone should try them.
- **Tone of the new rooms.** Their floor lies about 8 yalm below the halls but has the same tone. One step of tone is 15 yalm on this map, so this follows mapgen's own settings, and the stairs show the way down. It is no finding.
- **Rooms or halls?** The new rooms lie behind doors, but the game's data keeps no rooms apart here (rooms.geojson is empty). They are drawn as floor with walls, which fits R-02.
""")
