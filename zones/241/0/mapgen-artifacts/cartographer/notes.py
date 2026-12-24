import json
def h(i,f,t,b): return {"id":i,"for":f.split(),"text":t,"applies_to":{"box":b}}
D="decorator"; R="decorator reviewer"
json.dump([
h("gold-buildings",R,"No building the game map fills with gold has an outline in the drawing (R-06): the four guild and shop houses, the Consulate, the Manustery, the Chocobo Stables and the grove houses. Their floor is plain and the decorator adds fill and outline. The shapes are in walls.svg: guild houses wall-t288d1 with wall-t0c8f1, wall-t262b0, wall-t596d2, wall-t54aa7; Consulate wall-t83045 with wall-t0f442; stables wall-tb49df; Manustery wall-t4e511 and wall-te3818. The door checks report no line at these doors for that reason.",[740,1080,1526,1722]),
h("grove-low-ground",R,"The ground under the decks of the groves and the farm is natural floor, darker than the decks, so that the drop reads. The strips of it between deck and bank are closed off on purpose: nobody walks there.",[916,345,1448,1064]),
h("farm-water",D,"The lake is cut out of the floor and shows the paper until the water is drawn. Its shore has no line in the drawing. It runs from the north bank under the bridge to the south bank.",[955,712,1050,1016]),
h("canal",R,"The canal by the fountain is cut out of the floor in three pieces, with walls along its sides, dashed under the two small bridges. The water goes in the holes. The fourth, a sliver at the south wall near y 1430, is left out: the game map shows no water there.",[947,1270,999,1434]),
h("stairs-seen",D,"Stairs seen: from the deck down to the farm (1075 to 1101, 755 to 781); up to the residential gate (683 to 693, 1013 to 1035); up to the auction terrace, climbing east (1230 to 1254, 1625 to 1637); south side of the Manustery (980 to 1022, 1250 to 1262).",[640,755,1267,1640]),
h("gate-towers",R,"The two ovals beside the residential gate are its towers, full ovals as on the game map; the data has only their east halves. No floor inside them. The way between them is floor as far as the zone line at x 561, and nothing lies past it.",[560,945,696,1120]),
h("manustery-bank","reviewer","The bank south of the Manustery and the ridge to its east end free at (1060,1245) and (1061,1204): the building stands between them and closes the gap once it is drawn.",[996,1178,1084,1294]),
h("farm-outcrop","reviewer","The closed shape beside the lake is a tall rock in the data. The game map does not draw it.",[1037,815,1079,884]),
h("grove-step","reviewer","Under the deck near (1150,857) the ground steps up by about 2 yalm from the farm to the south groves. It has no line: a dashed one read as a wall across the deck.",[1140,840,1160,874]),
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Windurst Woods 241/0, cartographer, round r0

New drawing. There was no feedback and no open finding.

## What is drawn
- Streets, squares and guild yards as laid floor; the farm and the ground under the grove decks as natural floor; the decks on level 1.
- Banks and cliffs are natural walls. Decks, the residential gate, Leviathan's Gate, the canal and the auction terrace are built walls.
- The ways to Windurst Walls, Port Windurst and East Sarutabaruta are in `context`.

## Fixed earlier and kept
- F001: both holes between deck and platform are outlined and cut out.
- F002: the streets have the laid floor colour.
- F003: no straight walls at x 640; both towers are clean ovals and the way through is open.
- F005: the outcrop's outline closes on the bank.
- F006: the inner edge of the bank south of the Manustery is drawn.

## Left out on purpose
- Outlines of all buildings the game map fills with gold (R-06), so also the eight room groups.
- Lines on the hilltops, and the tops of the two earth arches: the ways below are open.
- The step in the ground under the deck near (1150, 857).
- Porches, tents and furniture.

## Checks
- All four exits can be reached.
- The islands `reach` lists are strips of low ground beside the decks and the small outcrop.
- `doors` finds no line at the 11 building doors, as those outlines are left out. `_opo` is the open end of the deck.
- `drops` lists many places without a line. I read the tallest ones only; most of those are building walls and the fountain.

## Unsure
- The farm rock at (1058, 850): in the data, not on the game map.
- The stables' fence at x 1407: thin, drawn because the game map shows it.
- The gate towers: their west halves come from the game map, not the data.
- Natural floor in the groves: the game map shows that ground only a little darker than the decks.
''')
