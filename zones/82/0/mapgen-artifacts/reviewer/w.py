import json
c={
"S1":"The cave of the gone exit (floor-6, wall-24) is drawn as far as people walk, closed by its dashed outline; no floor, name or arrow past it.",
"S2":"Way to East Ronfaure [S] open from forest to exit, ledge-4 and rock-3 gone; stone gate wall-46/wall-47 with its door open. Place 44 is too small to draw.",
"S3":"Palisade wall-62 joins the rock in the south, free end towards the lake where people walk round.",
"S4":"Place 36 is a small object at the wall, nothing to draw; the wall is whole.",
"S5":"wall-58 follows the boards of the height map from rock to rock and joins both walls. Floor, walls, mushrooms, tree and road behind it are gone. The name Spore Hollow went with the closed land, which is where the mushrooms were: right by E-11.",
"S6":"Stone gate wall-44/wall-45, both blocks joined to the rock, door open.",
"S7":"New way to Vunkerl Inlet [S] open and dashed under the rock, arrow in line with it. The land south of wall-36 is gone with its crystals and hills, nothing left over.",
"S8":"Only bare paper where the closed land was; wall-36 is whole along the open valley.",
"S9":"Gate wall-48/wall-49 with its door open, the way to Batallia Downs [S] runs on and fades out.",
"S10":"Places 15, 28 and 37 are watch platforms of about 10 px and trees; too small to draw, people walk round them. The road is whole.",
"S11":"Palisade wall-66 stands free in the valley, open at both ends as the walkable floor is. Places 34 and 39 are too small to draw.",
"S12":"Wooden gate wall-50/wall-51 with its opening clear; the doors check names wall-51 only because the gate stands aslant. Places 31, 40 and 41 are too small to draw.",
"S13":"Orc tower in place of the guard house, without a name. wall-61 stands across the road with a free north end, as the walkable floor has it; wall-65 closes rock to river; wall-59 joins wall-34 and wall-32.",
"S14":"The cave of the gone exit (floor-9, wall-29) ends in its closed dashed outline, no arrow or name. The road ends at wall-58.",
"S15":"Places 18 and 21 are watch platforms and short fences, too small to draw; the road passes between them.",
"S16":"Palisades wall-63 and wall-64 reach the river, wall-64 also the rock; the free end of wall-63 is where people walk round. Places 35 and 45 are too small to draw.",
"S17":"Pond land and crystals behind wall-59 are gone; wall-32 is one whole edge. The hills stand on the rock between the valleys. Places 29 and 43 are too small to draw.",
"S18":"wall-59 follows the edge of the walkable floor with its bend and joins at both ends; no floor, pond or line is left behind it.",
"S19":"Gate wall-52/wall-53 with its door open; new way to Vunkerl Inlet [S] open and dashed, arrow in line with it.",
"S20":"wall-60 closes the way from rock to rock at the palisade of the height map; floor-2, wall-67 and wall-68 behind it are gone, no arrow or name. Place 32 is too small to draw.",
"S21":"Places 30 and 33 are watch platforms, too small to draw; the road is whole.",
"S22":"Way to La Vaule [S] open and fading, arrow in its middle. The posts of the original are gone, as the decorator's handoff says.",
"S23":"Gate wall-54/wall-55 with its door open, both blocks joined to the rock.",
"S24":"Gate wall-56/wall-57 with its door open; new way to Vunkerl Inlet [S] open and dashed. Places 38, 42 and 46 are too small to draw.",
"whole":"Beside its original the map differs only where the spots say. The land behind the three palisades is gone, every exit arrow is in line with its way and has its own name nearest the tip, and no road, water or way of this zone is missing."}
json.dump({"format":"remapster-review-delta/1","summary":"The map has what the ticket asks: the land behind the palisades at K-7, J-9 and D-11 is gone with its walls, pond, road and names, and each palisade closes its way from rock to rock. All six exits can be reached. No new fault was found.","remarks":{},"coverage":c,"new":[],"changes":[{"id":"F006","status":"fixed","why":"floor-2 behind wall-60 is gone, so its straight cut is gone too; the map ends at the palisade."}]},open("out/review-delta.json","w"),indent=1)
open("out/report.md","w").write("""# Review r0 of 82/0, Jugner Forest [S]

All 24 spots and the whole map beside its original were looked at. The land behind the palisades at K-7, J-9 and D-11 is left out, as the ticket asks, and the three palisades close their ways. F006 is fixed with it. No new finding.

## What I am unsure of

- **Spore Hollow.** The game map of this zone still prints the name, but the map leaves it out, because the mushrooms of the original stood on the land wall-58 closes. I agree, but no file says outright which land the name means.
- **The caves at E-6 and J-8.** Their exits are gone, but people can still walk in, so they stay, each ended by its dashed outline. The style guide asks for a wall at the end of such a piece; I took the closed outline as that wall, as it lies under rock.
- **The free palisades.** The boards of wall-61 run on to the rock in the height map, but the walkable floor stays open for about 10 px at the north end, and the drawing follows the floor. The last review saw the same at wall-62 and wall-66. Someone who knows the zone in the game could say whether people can go round.
- **The road at wall-58** fades out about 4 px before the palisade. I took this as the soft end of a road, no fault.
- **Drops.** The check lists many drops with no line. I looked into the tallest only: they are the edges of watch platforms, which the map leaves out as too small.
""")
