import json
C=["cartographer","reviewer"]
def r(i,f,b,t): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
h=[
r("hut-roofs",["cartographer","decorator","reviewer"],[235,228,327,356],"The trims remove the roofs, eaves and porch roofs of the seven huts (rooms 505 to 511), which the game map fills with gold. They hid the rooms, the porches and the planks beside the huts. The gold shapes follow the roofs: take them from the game map or from the untrimmed view."),
r("round-huts",["cartographer","decorator","reviewer"],[139,218,197,289],"The round huts at (145,223), by the auction, and (191,283), by the Village Gate, are cut to their base. No room floor is in the data. The game map draws both gold."),
r("small-stalls",["cartographer","decorator","reviewer"],[142,208,277,329],"Six small thatched stalls are cut to a thin ring: (144,232), (144,238), (144,245) at the auction, (223,211) on the quay, (253,274) and (275,327). The game map draws them as small shapes."),
r("agency-house",["cartographer","decorator","reviewer"],[226,212,239,226],"The gold house in the middle of the quay is cut to a plain floor with two side pieces. It is a landmark with no room floor in the data."),
r("village-gate",["cartographer","decorator","reviewer"],[186,286,213,291],"The Village Gate is a palisade across the path with an open gateway in the middle. The cut leaves only a thin line of it at v 288. The game map draws a short stroke there. The way through is open. The small thatched lookout on the gate post at (195,288), which the game map draws gold, is cut away too: it stands high over the path."),
r("airship",["cartographer","decorator","reviewer"],[232,158,257,196],"The data has the airship's deck as floor at the end of the north pier (233,160 to 243,195) and its cabin as room 512 (243,177 to 256,187), but not its hull. Both are marked as scenery, and the cabin is removed. The game map draws neither: end the pier at v 195 and draw no room 512."),
r("moored-boat",["cartographer","decorator","reviewer"],[208,205,215,232],"The long shape in the water west of the quay is a moored boat. Nobody walks on it. The game map does not draw it."),
r("under-platform",C,[261,224,299,269],"Ground at 8.5 lies under the whole north-east platform (planks at 11) and shows round it. The trim under-platform shows it. The platform is the upper floor, with solid edges. Whatever is drawn of the ground below it follows the rule for one floor above another."),
r("other-platforms",C,[134,215,331,360],"The auction, middle, south and east platforms also stand over ground, but the data says nobody reaches it. The under-platform trim cuts some of those platforms open or away: use that trim only inside its own box, 261,224 to 299,269."),
r("tunnels",C,[165,206,313,332],"The dark ways between the clearings are tunnels under the rock: (165-193,243-268), (218-232,268-282), (250-272,207-225), (279-291,267-288), (246-257,308-330), (284-301,310-321). People walk through all of them. The game map shows them with paler lines."),
r("closed-tunnel",C,[130,253,148,265],"A tunnel leaves the auction clearing to the south-west and ends in the rock. It has no reached floor and the game map does not draw it."),
r("shore",["cartographer"],[140,150,337,240],"The street trim gives few lines along the shore. The under-platform trim has nearly the whole shore: take it from there."),
r("half-rooms",["cartographer"],[237,284,268,304],"Rooms 508 and 509 have floor only in the north half of their huts. South of about v 294 the picture shows the planks of the platform inside the hut walls: that is no street."),
]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Survey of Kazham, 250/0, round r0

## The trims

- `street`: the whole village, with every path, tunnel, platform, quay and hut room. One cut at 2.5 yalms over the floor takes away the tree crowns, the rock over the tunnels and the roofs. The eaves and porch roofs of the seven huts are marked as not floor, because the data counts them as places to stand and the cut spared them. The thatch and roof windows are dropped by name, as the cut left scraps.
- `under-platform`: the ground under and round the north-east platform, which the data says players reach. It lies 2.5 yalms under the planks, so it needs its own trim. Only the box 261,224 to 299,269 of it counts.

The airship at the north pier is scenery: its hull is not in the data, only its deck as floor and its cabin (room 512). The cabin is dropped.

## Cover

Passed: `street` 99.5 %, `under-platform` 100 %. Rooms 505 to 511 show whole. What stays hidden is the edge under six stalls and the red awnings.

"Floor no picture shows" lists hilltops, tree-covered rock over the tunnels, roofs, unreached ground under the other platforms, and the airship. The game map draws none of these as floor.

## Remarks and findings

None on this map.

## Unsure

- Whether players really get down to the ground under the north-east platform. The data says so; I did not find the way down.
- That room 512 is the airship's cabin. I judge it by its place beside the deck, its ship-like panelling and its standing alone in the sea.
- The shore has few lines in `street`; the other trim has them.
""")
