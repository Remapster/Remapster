import json
r='out/'
d=json.load(open(r+'review-delta.json'))
d['summary']="All seven open findings are settled: the doorways are gaps in one wall line, the platforms and stairs are drawn as on the other maps, both columns stand on the low floor, and a red arrow marks the drop. Every way is open and the walls join. One new blemish: the light border of the arrow pales the wall lines beside it."
f=lambda i,w:{"id":i,"status":"fixed","why":w}
d['changes']=[
f("F001","both columns are on the map, drawn by the cartographer for F006 as wall-tde62f and wall-t62f72; a second pair of circles would be wrong. Small dark outlines suit them, as people walk round them."),
f("F002","the three discs are plain brown rings with no pond fill, same place and size"),
f("F003","the arrow one-way-north-ledge starts on the hall floor, crosses the ledge at about x 992 and has its head on the low court, clear of platform, column and walls. The slant is a fair answer to the narrow way through."),
f("F004","the three squares have the thin brown outline and the paper fill"),
f("F005","the six lines run from x 1014 to 1034, close to both walls"),
f("F006","both columns are closed outlines on their traced lines at (996, 921) and (1052, 921), with no floor inside"),
f("F007","all nine doorways are one wall line with a gap, 8 px between the line ends and on the same axis; corridors and bends end on the chamber walls with nothing poking through")]
d['new']=[{"role":"compose","cell":"H-7/a3","box":[966,888,1000,948],"ids":["one-way-north-ledge","wall-tde62f","wall-t9f1eb"],"severity":"low","category":"readability","title":"The light border of the red arrow pales the walls beside it",
"text":"The soft light border of one-way-north-ledge lies over the lines next to it. The western column wall-tde62f and the wall at x 971, y 905 to 930, come out greyish, while the same column and wall on the east side are full dark brown; the ledge and the corner of the western platform pale a little too. Right: the border lightens the floor only and the lines keep their full colour, as round symbols (L-06). The arrow itself is right where it is."}]
json.dump(d,open(r+'review-delta.json','w'),indent=1)
open(r+'report.md','w').write("""# Review of map 72/2 after the zone review

F001 to F007 are all fixed. One new finding, low, for compose: the light border of the red arrow pales the wall lines beside it. Every cell was looked at.

Unsure of:

- **The red arrow.** That the drop works one way rests on the data (4.4 yalms, no stairs or ramp back) and on the zone review. Nobody tried it in the game.
- **The arrow's border.** E-09 asks for a soft light border and does not say whether it may lie over lines. The finding goes by L-06, which is about symbols. The editors may see it otherwise.
- **The other maps of the zone.** This folder has only map 72/2, so that the platforms, columns and doorways now match the other maps was judged by the text of the findings, not by looking at those maps.
- **The south stairs.** The game map ends at the door before them. Whether players get through that door was not checked.
- **"Arrapago Remnants".** It names the whole map and stands as a place label where the game map prints it. The editors may prefer it as part of the title.

The checks: reach lists two places that handoffs explain as meant, and both reasons hold. Doors lists only _20u, a lid in the floor. The drops at the top of the list are the posts of the platforms and the pilasters along the walls, as in the last review.
""")
