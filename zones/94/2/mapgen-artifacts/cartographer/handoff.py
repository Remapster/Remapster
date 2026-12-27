import json
E=lambda id,to,text,box,meant=False:{**{"id":id,"for":to,"text":text,"applies_to":{"box":box}},**({"meant":True} if meant else {})}
both=["decorator","reviewer"]
h=[
E("bridge-broken",both,"The east arm of the forked bridge is broken in this zone: the planks between about (1121,830) and (1136,846) have fallen into the pond, a gap of about 4 to 5 yalm. The game map draws it whole. The gap and the torn ends are meant. People reach the Rhinostery over the stone bridge from the lakeside street.",[1108,808,1156,862]),
E("pond-shops",both,"The three shops on the pond are gold on the game map. They have plain floor in the shape of their decks and no outline here (R-06); the gold shapes and their outlines are the decorator's. Only the west shop has a walkway to the street; the game map also draws walkways to the other two and one between the west and middle shops, but the data has none.",[844,894,1026,984],True),
E("rhinostery-gold",both,"The Rhinostery's two houses, their roof terraces at 9.75 yalm, the footbridge between them and the stairs up along the south house lie inside the gold shape of the game map (R-06). Nothing of them is drawn: the floor at street level runs on under them. North house about (1222,974) to (1339,1030), south house (1222,1084) to (1340,1148), footbridge about (1258,1030) to (1275,1070).",[1220,972,1342,1150]),
E("stairs-seen",["decorator"],"Stairs outdoors: a flight on the Rhinostery's south side goes down east from the upper ground (4 yalm) to the lower terrace (1.3 yalm), about x 1242 to 1267, y 1152 to 1171; plain floor is left there. The wall along y 1152 stands above it and is meant to end free at 1250.",[1240,1150,1270,1172]),
E("grove-yard",both,"The yard of the Gingerberry Grove house has no way to the road in the data: the data ends at x 576 and the ways between them, which the game map draws further west, have no geometry. Its island is meant. The house is gold on the game map, about (577,787) to (621,890), with a porch on its east side to x 635. The floor west of x 576 and north of y 736 fades out along the game map's lines.",[536,700,656,932],True),
E("west-end",both,"The road into Gingerberry Grove fades out at the west where the data ends. The other houses of the grove on the game map have no geometry on either map and are left out.",[536,1000,600,1090]),
E("islet",both,"The islet in the pond is drawn as the game map draws it. Nobody seems to reach it; its shore keeps the full line because it is coast (S-04).",[1072,862,1136,939],True),
E("river-banks",both,"The banks of the Blacktea River lie outside this map's data. Their shape is measured in the 3D view of the whole zone, to within a few px: down to about y 540 they agree with the game map, further south the river really runs south-east under the ground and ends at (1600,756), while the game map bends it west and ends it near (1540,890). It needs water inside and its name to make sense. The north end is open on purpose, as on the game map.",[1500,438,1630,760]),
E("gates",both,"Two stone gates cross the ways, at (834,1010) to the grove and at (1030,1090) to the south road. Each is drawn as two short walls with the opening between its piers, about 3 yalm wide. The game map leaves them out.",[815,985,1056,1095]),
E("gardens",["decorator"],"Vegetable beds: about (1075,992) to (1138,1034) on the lakeside street and (1280,917) to (1343,960) on the Rhinostery. No drop of 1 yalm, so no line.",[1075,915,1344,1036]),
E("wooded-land",["reviewer"],"The data counts the wooded banks round the roads and the pond as floor; the game map does not and they are left as paper. The 94/1 passages listed at (969,735), (1221,735) and (1613,735) are such banks and have no floor on purpose. The one real way to 94/1 is the path at (1087,736).",[576,735,1728,1376]),
E("south-end",both,"The south road ends at the data's edge at y 1376 with no exit or passage there. It fades out from y 1330, as on the game map.",[876,1326,912,1376]),
]
json.dump(h,open('out/handoff.json','w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write('''# Report, 94/2 Windurst Waters [S], r0

First drawing. There were no remarks and no findings.

## Drawn

- The road from Gingerberry Grove, the lakeside street, the south road and the path north to 94/1, bounded by their banks. The wooded land beside them is no floor here, as on the game map.
- The forked bridge, the Rhinostery's island with its lower south terrace, the deck in the east, the islet, the shore of the pond and the banks of the Blacktea River.
- Laid floor on the street, the bridges, the shops and the Rhinostery; natural ground on the roads, the grove and the islet.

## Different from the game map, on purpose

- The east arm of the forked bridge has a gap: it is broken in this zone.
- Only the west shop on the pond has a walkway.
- The Rhinostery's island reaches further north, to y 915, as in the data.
- Two stone gates are drawn that the game map leaves out.
- The Blacktea River follows its real course, which lies up to about 100 px east of the game map's in the south.
- The west of Gingerberry Grove is left out: the data has no geometry there. Short ends fade out at the edge.

## Left out on purpose

- Outlines for the gold buildings (R-06), and with them the Rhinostery's roof terraces and footbridge.
- Traced lines round trees, fallen planks, stands, garden beds and the terrain's straight ends, and shore of the water in the far east (x over 1670), which the game map does not show.

## Unsure

- Whether the editors want the west of Gingerberry Grove drawn after the game map although the data has nothing there.
- The river: its course is read from 3D views, a few px of error. In the south it lies under the ground; it could also stop near y 560 or follow the game map.
- Whether the road's south and west ends are open to players.
- Whether players can get to the grove's house. Its lines have full strength.
''')
