import json
d={"format":"remapster-review-delta/1",
"summary":"The three lava openings are now closed pits with the dark fill, whole in shape, and nothing lies over them. The cave wall joins the north and east ones, and the hall and the ways beside all three stay open. No new findings.",
"remarks":{},
"coverage":{
"I-6":"unchanged; end chamber, tunnel and hall wall join, way open",
"J-6":"north pit is closed and filled up to its line, with its lobe behind the cave wall; wall-t6195e meets it on both sides. East pit likewise. The drops listed at 1252,772 and 1243,771 are inside or at the rim of the north pit",
"I-7":"unchanged; tunnel, slope and rock pillar in order, ways open",
"J-7":"lower part of the east pit closed, cave wall joins it; hall and tunnel beside it open. The drops listed at 1308,826 and 1308,836 lie inside the east pit",
"I-8":"unchanged; ways open, the low banks in the cave floor need no line",
"J-8":"south pit is closed and filled up to its line, floor open on both sides of it",
"I-9":"unchanged; south wall of the bend in order"},
"new":[],
"changes":[
{"id":"F001","status":"fixed","why":"wall-tfdfd6, wall-t931ca and wall-t900d2 are closed lines with data-pit, filled dark up to the line, and floor-1 is cut out under them. The shapes match the red of the game map, lobes too, and wall-t6195e meets the north and east ones. The data does have floor in them, as the cartographer says, but in 3D the south one is an opening sunk in the cave floor with glowing red sides, so a pit is right."},
{"id":"F002","status":"fixed","why":"All six lava shapes are gone from decor.svg; no pale fill or thin edge lies over the three pits."}]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r0 after the zone review, map 269/2, Moh Gates

F001 and F002 are fixed: the three lava openings are pits now. No new findings.

What I am unsure of:

- Whether people can walk on the lava. The walkable data has floor in all three pits at about -60.5 yalm, but its search for reached floor was off. In 3D the south one is an opening sunk in the floor with glowing red sides. If people do walk there, W-12 does not fit, on 269/1 either.
- I do not have 269/1 here, so I judged the likeness of the pits by the text of F001 and by W-12, not by its drawing.
- Markers for a zone passage lie at 672,1153 and 1120,768, in closed end chambers. The brief lists no exits, and neither the data nor the game map shows an opening. If they are real exits, the brief lacks them and the map needs their names.
- `drops` still lists 12 places with no line. The tallest, 3.8 yalm, is at the north pit; the others are 1.2 to 1.6 yalm high and short, and I take them for uneven cave floor.
""")
