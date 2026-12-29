import json
def h(id,to,text,box,**k): return dict(id=id,**{'for':to},text=text,applies_to={'box':box},**k)
D,R,S=['decorator'],['reviewer'],['surveyor']
H=[
h('gold-houses',D+R,'The five grove houses are gold on the game map: no outline and no door gap (R-06), only plain floor under them. The gold shape needs its own outline. The empty room groups are removed.',[360,600,660,1500],meant=True),
h('gold-huts',D+R,'The three huts on the lake are plain floor without a line, for the gold shapes to cover. The jetties and the link between the west and the middle hut have their edges. The west hut has no room in the data, but the game map draws it gold.',[840,890,1028,994],meant=True),
h('gold-rhinostery',D+R,'The Rhinostery is one gold shape: two ovals, the bridge between them at (1261-1274, 1029-1083), and its stairs on the south side (1243-1308, 1134-1150). Its walkable roof terrace is not drawn as an upper level (R-06). In the game people walk under the bridge.',[1220,970,1342,1152],meant=True),
h('rhinostery-steps',D+R,'Stairs go down east at (1243-1268, 1152-1171), from 4 to 1.2 yalms. The ledge on y 1152 starts at their west side, where the gold stairs stand on the game map, so its west end is free.',[1236,1140,1340,1192]),
h('two-storey-deck',D+R,'Wooden deck, about 1.3 yalms above the yard, with a step at its south side, drawn at (635-648, 857-869) so that the way up shows beside the gold; in the data it is at (630-640), partly under the landing (F001). stairs.deck has to take the new width. Stairs climb south at (623-635, 814-838) to a landing (610-634, 819-857) at 10 yalms, which is not drawn: the game map fills it with gold. The deck runs to the bank on the east; the gap of 1 yalm there is left out.',[610,796,656,872]),
h('exit-port-windurst',D,'The way leads south and west. The generated label and arrow point north over the lake. The game map has the arrow at about (1026, 1315-1390), pointing down, with the name under it. Turn the arrow and move the label there.',[870,1149,1045,1376]),
h('way-north',D,'Passage to map 238/1 at (1087, 735). The game map has an arrow pointing up above it, at about (1078, 550-635).',[1055,684,1110,767]),
h('cloth-tunnels',D+R,'Cloth tunnels stand over the ways at (612-760, 1024-1068) and (916-1036, 1120-1276). The game map draws both ways open, so they are drawn open with solid sides, and the way past the exit has data-covered="no".',[612,1020,1040,1276]),
h('hills-left-out',R,'The data has walkable ground on the hills behind the banks. As on the game map it is bare paper. So the cuts to 238/1 at (969,736), (1221,735), (1548,736) and (1596,736) get no floor; the real way is at (1087,735).',[940,725,1620,747],meant=True),
h('islet',D+R,'Islet nobody reaches: floor with a paler shore line (F-03).',[1070,860,1142,946],meant=True),
h('shore-line',D,'The shore, the quay, the walkways and the Rhinostery island bound the lake; the water goes inside. The Blacktea River has no data here and no line: take it from the game map if it is drawn.',[770,760,1535,1310]),
h('shore-spit',R,'The game map has a small spit of land at about (1370-1410, 1165-1210). The traced shore has none, so the shore follows the data.',[1360,1155,1460,1225]),
]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Windurst Waters, map 238/2: cartographer

There were no remarks. r0 had no findings; r1 has one, F001.

## Round r1
- F001: the step up to the deck of the two-storey house is drawn 5 to 8 px farther east, at x 635 to 648, as on the game map. wall-3 starts at x 648, so the opening shows beside the gold landing. This is a little off the data on purpose.

## Drawn
- The sunk ways and house yards of Gingerberry Grove, from the traced bank lines, joined into closed lines.
- The way along the lake, with its built quay; the way to Port Windurst; the way north to map 238/1.
- The walkways, the Rhinostery island with the ledge on its south side, the hut jetties, the deck of the two-storey house.
- The whole shore of the lake, and the islet with paler lines.
- The main floor for the colours is set to 3 yalms. The computed value was 10, from the hills that are not drawn.

## Left out on purpose
- Hills behind the banks: walkable in the data, bare paper on the game map.
- All room outlines, the Rhinostery terrace and the upper landing of the two-storey house: gold on the game map (R-06).
- Traced lines on the hills, round furniture and round houses, and those where the data was cut.

## Moved
- Bank lines were joined across the houses and tunnel mouths, where the trace stops.
- The lines at the tunnel's south-west mouth follow the bank, not the tunnel's end.
- The east half of the islet's shore is drawn by hand from the height map.

## Unsure
- The hills: whether players can really get up there was not checked in the game.
- The change from natural to laid floor at the west and south ends of the lake way is a choice: stone and grass blend there.
- The game map has a small spit at about (1390, 1190) that the data does not show.
- The exit label starts out pointing north, over the lake. The decorator has to turn it.
''')
