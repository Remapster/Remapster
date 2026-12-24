import json
A=["decorator","reviewer"]
def h(i,t,b=None,f=A):
    o={"id":i,"for":f,"text":t}
    if b:o["applies_to"]={"box":b}
    return o
json.dump([
h("gold-buildings","The game map fills the three warehouses, the consulate with its walled garden, the Orastery, the Air Travel Agency and the four ships with gold (R-06). None has a room outline, and the walls round them have no door gap, so the door check calls their doors shut on purpose. The gold shapes go exactly on wall-t0b1fc, wall-t4ad39, wall-ta4152, wall-t383f3, wall-tce9d9 with wall-tab0db, and wall-t2dd74."),
h("orastery-stairs","The game map draws the two inner lines (x 560 and x 643, down to y 904) on top of the gold, beside the stairs up to the terrace. Both strips are open at the north (y 858). Stairs run down each strip. The rings of the dome are yours.",[540,790,664,966]),
h("half-ring","The half ring south of the Orastery is reached only through the hall's south door (602,949). The line at y 871 is a real parapet, 1.9 yalm high, on the game map too. The ring looks shut off, but that is how it is.",[472,868,732,1038]),
h("ships","The four shop ships are landmarks, not drawn here. Their hulls, from the terrace trim: guild x 394 to 438, y 948 to 1072; Kususu's x 973 to 1098, y 934 to 973; Hohbiba-Mubiba's x 973 to 1098, y 1062 to 1101; Guruna-Maguruna's x 937 to 1062, y 1203 to 1242. The slim hulls beside them are floating walkways: they are floor, with a closed outline, as on the game map.",[352,916,1144,1260]),
h("passages","Remark rock-passages: the two covered passages have the land colour and thin dashed side lines (E-08), open at both mouths. People walk through them.",[784,660,1334,840]),
h("upper-river-bridge","Remark upper-river-bridge: the bridge at x 1114 to 1190, y 579 to 598 is floor on level 1 with two side lines and open ends. Nobody reaches it. The river runs on above and below it: no water over the bridge.",[1114,579,1190,598]),
h("river-fall","The river drops from about 6 to -3 yalm at y 633, below the upper bridge. No line is drawn there, as on the game map.",[1114,600,1190,660]),
h("land","The capes, the west shore and the south-east shore are land in the paper colour with only their shore line: no floor there. Water must stay outside these lines. The five islets, the lighthouse island and the middle of both ringed jetties have a paper floor, so that they stay land over the water."),
h("moved-lines","Moved a little on purpose: the islet at (885,1310) about 10 px east on its west side, clear of the cape; the cliff west of the warehouses 3 to 5 px west, clear of the wall.",[826,600,912,1340]),
h("stairs","Stairs seen: residential terrace at x 1583 to 1604, y 468 to 475; residential corridor at y 372 to 384 and y 420 to 433; Orastery, both side strips, y 858 to 875; Air Travel Agency, outside stair at about (1656,804); consulate front, round steps at about (655,712); small steps before the warehouse doors.",None,["decorator"]),
h("unreached","Drawn as parts nobody reaches, with lighter lines: the two docks and two ringed jetties in the bay, the lighthouse platform, and the niches beside the west gate, which end at the edge of the data at x 192. The tower of the lighthouse, the poles beside the docks and the round stall at (1726,881) are landmarks for the decorator."),
h("airship","The airship and the walkway to it beyond the pier (x 1706 to 1776) are not drawn: the game map shows neither and the data has no geometry for the walkway.",[1696,948,1806,1060]),
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Port Windurst, map 240/0: cartographer, round r0

The map is drawn from scratch: streets, piers, the half ring, both river banks, the whole coast, islets, docks and the lighthouse island.

## Remarks

- **rock-passages**: done. Both passages have the land colour and thin side lines, with open mouths. The lines are dashed, by E-08 (2026-12-23); the game map draws them solid.
- **islets**: done. All five islets of the game map are drawn. All five are also in the data, so their shape comes from there.
- **upper-river-bridge**: done. A plain bar at x 1114 to 1190, y 579 to 598, with two side lines and open ends.

## Kept from earlier runs

- F002: the cliff runs round behind the third warehouse, with floor between.
- F005: a clear strip runs between the consulate's garden wall and the cliff.
- F006: the quay sides above the river bridge are straight from y 730 to 758.
- F009: the east cape ends in a rounded tip at y 1351, below the grid line.

## On purpose

- Buildings the game map fills with gold have no room outline and no door gap (R-06). The door check therefore calls them shut.
- The ways to Windurst Waters and Windurst Woods are open ravines, so their sides are solid; the one to West Sarutabaruta is a tunnel, so its sides are dashed.
- Nothing is drawn past the residential exit.
- One islet and one cliff are moved a few px, to stay clear of the lines beside them.
- The airship, its walkway and the hilltop west of the harbour are left out as floor.

## Unsure

- Dashed or solid sides for the two passages: the remark says "thin lines" as on the game map, E-08 says dashed.
- The niches beside the west gate are floor in the data; the game map shows them in the land colour. They are drawn as floor with lighter lines.
- The south-west shore goes on to the edge of the data at y 1728; the game map fades it at about y 1472, where its compass stands.
''')
