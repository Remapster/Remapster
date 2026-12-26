import json
d={"format":"remapster-review-delta/1",
"summary":"The map matches its original, and all ten gone exits are closed: three ways by walls at the rockfalls, the Fei'Yin mouth by a straight wall, the six tower stairs by an end line. No exit label or arrow is left over. One low blemish: the shut hall to Fei'Yin has solid sides where the original has dashed ones.",
"remarks":{},
"coverage":{
"S1":"wall-27 closes the whole mouth, where the fallen gate lies in the texture; the hall behind is pale. Its sides wall-28 and wall-29 are solid, dashed in the original: low finding. The paler frame in floor-9 is the same in the original",
"S2":"wall-26 closes the way at the rockfall from side to side; wall-36, wall-37 and floor-2 keep the original's shape, pale, as nobody gets there, so their change away from the listed place has its reason. Their loose ends at x 706 are where the data's floor ends, faded as in the original. Northwest tower: end line at the grille, fine",
"S3":"wall-32 closes the covered way of the middle tower, tower as in the original",
"S4":"wall-31 closes the covered way of the north tower, tower as in the original",
"S5":"wall-34 closes the covered way of the east tower, within 2 px of the grille in the texture",
"S6":"the sea's name reads well and stands as in the original; only its note changed",
"S7":"wall-20 closes the way at the rocks from side to side; the piece behind is pale and its dashed tunnel ends closed at x 652, where the data's floor ends",
"S8":"wall-33 closes the covered way of the southwest tower, tower as in the original",
"S9":"wall-35 closes the covered way of the south tower, within 2 px of the grille in the texture",
"S10":"wall-23 closes the way at the rocks and trunk from side to side; the piece behind is pale and its dashed tunnel ends closed at y 1459, where the data's floor ends",
"whole":"same walls, ledges, coast, towers and three ponds as the original; exits, arrows and their names are gone. The game map and the texture show no further way, road, water or building that differs. Its colours are the zone's own"},
"new":[{"role":"cartographer","cell":"J-4/b4","box":[1238,532,1259,586],"ids":["wall-28","wall-29"],
"severity":"low","category":"design","title":"The sides of the shut Fei'Yin hall are solid, not dashed",
"text":"wall-28 and wall-29 are solid from y 586 to y 532. The gate building lies over this hall, and the original dashes the same sides from about y 564 north (E-02, L-05), so here the hall reads as an open way between two walls. Right: the part north of about y 564 dashed as in the original, still pale with data-unreached, the part south of it solid. rm-s-trail with data-unreached does this on wall-1 to wall-4. The hall's shape, the closing wall-27 and the pale tone are right and stay."}],
"changes":[]}
json.dump(d,open("out/review-delta.json","w"),indent=1)
open("out/report.md","w").write("""# Review r0, 134/0 Dynamis - Beaucedine

The map is its original with all ten exits closed. One low finding: the sides of the shut Fei'Yin hall are solid, dashed in the original.

Unsure of:

- A paler rectangle, (1234, 526) to (1263, 586), shows round the Fei'Yin hall: floor-9 has an opening wider than the hall. The approved original has the same, so it is no finding. If it is to go, it should go on both maps.
- The grilles in the tower stairs: I compared the northwest, south and east towers with the texture. The grille lies about 2 px on the tower's side of the drawn end line, not past it as the handoffs say. Too small to matter. The other three I judged by the map only.
- The highest ground looks lilac beside the brown of the low ground, from the zone's own colours. F-09 leaves that to the editors.
- lint's loose ends: wall-36 and wall-37 end at the edge of the data. The others are not on the list of changes. The drops without a line I left too, as none lies at a change that needs one.
""")
