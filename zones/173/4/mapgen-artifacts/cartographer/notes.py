import json
DR=["decorator","reviewer"]
h=[
{"id":"chasm-pits","for":DR,"applies_to":{"box":[1000,910,1046,1008]},"text":"wall-1 and wall-2 are the two pits across the big chamber, about 7 yalm deep, with no floor people walk at the bottom. They now carry data-pit (W-12), so compose fills them up to the line. For F001: take out the decor fills chasm-north and chasm-south, and add no other fill. The ground between the pits is the rock bridge people walk over. The cleft running on under the rock to the north and south is not drawn."},
{"id":"south-pools","for":DR,"applies_to":{"box":[840,1144,952,1208]},"text":"F002: wall-10, wall-12 and wall-14 are now open shore lines that end on the chamber wall; the wall is the rest of each pool's edge, and the floor is cut along the shore. The water fills need these closed outlines. water-pool-10: 852,1155 857,1149 863,1150 866,1164 863,1171 857,1174 850,1172 844,1166. water-pool-12: 877,1187 880,1180 879,1169 887,1171 895,1178 910,1178 914,1183 920,1188 918,1196 913,1201 908,1197 897,1196 889,1201 877,1199. water-pool-14: 937,1177 931,1178 926,1175 926,1165 931,1158 941,1156 945,1161 945,1166. On purpose the water covers the rock bank between it and the wall, up to 9 px at pool 10 and 4 px at pool 14, and the coral shelf in pool 12."},
{"id":"pools","for":DR,"applies_to":{"box":[660,890,1410,1200]},"text":"The 23 thin lines of class rm-s-water_edge are the edges of the shallow dark pools, cut out of the floor on purpose. Fill each with water, and draw no second edge. S-04 gives pond edges to the decorator; they stay in the drawing because F002 asks for them here. Where a coral shelf hangs over a pool the outline is simplified. Four at the east end, each beside a shelf (near (1379,920), (1402,906), (1396,1019) and (1316,1019)), follow the dark patch in the texture and are larger than the water in the data. The game map shows only the pool at the south end."},
{"id":"open-ends","for":DR,"applies_to":{"box":[620,795,1175,962]},"text":"Both passages, to 173/2 at (640,960) and to 173/1 at (1152,832), are open. The floor beyond, up to y 910 and y 800, is context and ends where the game map ends it. The tunnels do run on behind the cut in the geometry of the zone; the note of the last run that nothing stands there was wrong."},
{"id":"coral-shelves","for":DR,"text":"Coral shelves have no outline. At (1424,956) and (1316,880) the wall runs under the shelf and leaves its outer end off the floor, as the game map does. The level 1 pieces of the brief, also the two it says cross the floor, P325 at (704,1129) and P201 at (904,930), are the tops of flowers and coral branches, not bridges: no bar and no hidden wall is drawn for them. What the drops check lists is of the same kind: shelves, corals and plants on the floor."}]
json.dump(h,open('out/handoff.json','w'),indent=2)
json.dump([{"id":"F002","reply":"fixed","text":"All three pools now reach the chamber wall, and floor-1 is cut along their shores. wall-12 runs from the wall at (877,1187) round to the wall at (920,1188), with both bays water. wall-10 and wall-14 end on the wall too. There the water covers the narrow rock bank behind it, so it goes past the x 853 and x 941 you name, to the wall at x 844 and x 945: stopping at the water's own edge would leave a pale scrap of floor nobody can reach. The three are open lines now; the closed outlines for the water fills are in the handoff, south-pools. wall-t5ef84 got one point, (941,1156), where wall-14 meets it.","changed":["wall-10","wall-12","wall-14","wall-t5ef84","floor-1"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Korroloka Tunnel, 173/4, round r0 of the regeneration

The drawing was checked against the style guide of today. Walls, passages and the shape of the floor already fit it and stay as they were.

Changed:
- **Pits** (W-12): `wall-1` and `wall-2` were marked as holes. Nobody walks at their bottom, so they are now pits, and compose gives them the brown pit fill.
- **South pools** (F002): `wall-10`, `wall-12` and `wall-14` reach the chamber wall, and the floor is cut with them.
- **Styles**: the drawing still carried the old line widths and floor colour; it now has those of `tokens.css`.

Left as it is, on purpose:
- The two passages end at y 910 and y 800, where the game map ends them.
- The brief lists two upper floor pieces that cross the floor, at (704,1129) and (904,930). They are flowers and coral branches, so no bridge is drawn.
- Not drawn: the high burrows, the ends of the cleft under the rock, coral shelves, small plants, and a tiny gap in the south corridor's east wall at (907,1078).
- The drops check lists places without a line. They are shelves, corals and plants standing on the floor.

Unsure of:
- Who draws the pool edges. S-04 gives the edges of ponds inside the floor to the decorator, while F002 asks for them in this drawing. They stay here, and the handoff asks for no second edge.
- At pools 10 and 14 the water is drawn over a narrow rock bank, up to 9 px wide, to meet the wall. The data's water ends before it.
- The game map shows only the south pool of the 23. The others are drawn because the data and the texture have them.
""")
