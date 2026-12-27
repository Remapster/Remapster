import json
def e(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
C="cartographer";R="reviewer";D="decorator"
h=[
e("kulatz-bridge",[C,R],"Kulatz Bridge and West Gate have floor at height 9.5 to 10 that shows in the street trim, but the data has no walkable floor there: players do not reach it. The game map draws it, so it stays on the map (F-03: a part nobody reaches). The data also puts water at height 9.95 over this box; that is the bridge floor, not water. The river is at -8.",[126,286,212,366]),
e("kulatz-shops",[C,D,R],"The three shops on the bridge are cut above their ground floor: only a thin outline is left, and inside it the river shows. They are buildings, gold on the game map, not open water. Their roofs and roof terraces (16 to 26) are removed, as they hang over the bridge.",[156,306,204,354]),
e("west-gate-towers",[C,D,R],"The two round towers and the arch of the West Gate are removed over 3 yalms: they hide the end of the bridge. The game map draws the towers in gold; their feet are left as thin lines.",[126,341,147,362]),
e("north-gate-houses",[C,D,R],"The roofs of the two gatehouses of the north gate are removed, as they hide the two small floors behind door _2f7. The game map draws the gatehouses in gold.",[219,115,254,131]),
e("street-chimneys",[C,D,R],"Two big chimneys stand in the wall on the north side of Firewater Circle, at (174, 231) and (190, 231). They are cut, since their tops hang over the street; two arcs in the wall lines show their feet. The game map draws them as circles.",[168,225,197,236]),
e("auction-house",[C,D,R],"The long oval west of Firewater Circle is the auction house, gold on the game map. It has no roof in the data and the river shows inside: it is a building, not water. Only the two small floors behind doors _2f3 and _2f4 are inside.",[148,232,169,286]),
e("firewater-dome",[C,D,R],"The tower on the round basin in Firewater Circle is cut over 3 yalms; the basin itself shows. The game map draws it as a round green place.",[194,253,219,278]),
e("gold-street-shops",[C,D],"The five shops of Gold Street keep their roofs, as the game map fills them with gold and the data has no floor inside. The roof edge hides at most about 1 yalm of street. Awnings, tents and tree tops in the streets are removed; the rectangles in the wall lines are the tents' feet.",[238,248,411,322]),
e("cranes",[C,D,R],"Two wooden cranes with a closed lift cabin each (doors _2f5 and _2f6). The cabin floor (-0.6) shows. The cabin tops (3.85 to 4.85), pieces P5 and P6 in the brief, are marked notfloor: they are no walkways and no bars over the street.",[272,313,292,332]),
e("metalworks",[C,D,R],"The Metalworks tower, the five round tanks, their outer wall, the chimneys, the round towers and the two trestles to the cliff are kept: the game map draws them and none hides walkable floor. The wall lines trace few of them: draw them from the picture. The straight line through the tower at u 167 is the edge of a water sheet, not a wall.",[78,140,380,277]),
e("water-sheet-edges",[C],"Straight lines far from the streets, as at u 72 and u 200, are the edges of the data's water sheets, not a shore. The shore in the west is the foot of the cliff, cut at about street height, so it stands a little back from the water line.",[66,8,360,400]),
]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Surveyor's report, 87/0 Bastok Markets [S], round r0

## Trims
One trim, `street`. No walkable floor lies over other walkable floor, so one is enough.

- A cut 3 yalms over the floor takes away roofs, arches, awnings, tents and tree tops.
- Kept, because the game map draws them and they hide no walkable floor, or next to none: the Metalworks tower, its tanks and outer wall, the chimneys and round towers beside it, the two trestles, and the shop buildings of Gold Street.
- Marked as no floor: the tops of the two lift cabins hanging from the cranes (P5 and P6 in the brief).

The cover passes: 99.8% of the target and 99.7% of all floor.

I tried keeping the whole cliffs too. It gave a second line along the cliff tops, so they stay cut.

## Floor no picture shows
Nobody reaches any of it. By place and height it is shop, gatehouse and tent tops, wall tops and far high ground. I looked at the bridge shops and the cranes in 3D, and judged the rest from the top views and heights.

## Remarks and findings
None in this round.

## Unsure
- `kulatz-bridge`: the data has no walkable floor on Kulatz Bridge, though the game map draws it. I take it as closed to players in this zone; the data does not say why.
- `street-chimneys`, `west-gate-towers`, `north-gate-houses`: the game map draws these, and I removed them for the floor under them. I did not test how much floor each would hide.
- `kulatz-shops` have only thin outlines, while the Gold Street shops have roofs. The two groups look different in the picture, though both are gold on the game map.
""")
