import json
H=[
{"id":"reached-floor-wrong","for":["coordinator","cartographer","reviewer"],"text":"The walkable data of this map is wrong. It counts only a rock ledge at E-3 as reached (780 yalm2, height 6.5 to 19.5) and the whole plateau (1005797 yalm2) as floor no path reaches. This zone has no exit, which may be why the search began in the wrong place. Do not draw the plateau as unreached (F-03), and do not take floor-L0 or the main floor height from this data. The ledge is no floor people walk on. The traced wall lines are broken pieces for the same reason: keep the approved walls of the original 102/0 where the ground is the same. The cover cannot pass until the walkable data is made again from a point on the plateau."},
{"id":"tunnels-gone","for":["cartographer","decorator","reviewer"],"text":"The tunnels between the gorges and the cave mouths to Ordelle's Caves are gone in the game: no mesh ri_tua_*, lat_ta_ed2_m or lat_ta_ed3_m is left, and 14 pieces lat_ta_futa_m stand at the old mouths. Take out the covered ways and close the gorge walls there. Pieces stand at (map units) 146,252; 322,219; 198,172; 98,132; 131,182; 182,299; 267,314; 244,214; 203,222; 226,347; 355,170; 379,186; 283,194; 316,190. This covers rows 4 to 8 and 10 of the table."},
{"id":"crag-gone","for":["cartographer","decorator","reviewer"],"text":"The Crag of Holla does not stand here: its site at K-8 is open grass (row 1), seen in 3D and in the plateau trim. Take out its walls and its landmark, and draw plain natural floor.","applies_to":{"box":[320,240,397,286]}},
{"id":"hollow-i7","for":["cartographer","reviewer"],"text":"A hollow in the rock, open to the north at (283, 210), runs south under the rock to about (284, 216) and ends there. Only the trim below shows it. The game map does not draw it. It is the same mesh, pl_moaana_coo1_m, that lies here in this zone; its floor is at -12 to -10.","applies_to":{"box":[281,209,286,217]}},
{"id":"below-use","for":["cartographer"],"text":"Use the trim below only for the hollow at I-7. Everywhere else it shows the same ground as plateau, and the bare square around the hollow is where the rock is cut away.","applies_to":{"box":[278,207,288,217]}},
{"id":"rows-not-checked","for":["cartographer","reviewer"],"text":"Rows 2, 3 and 9 of the table (M-7, I-12, E-3) are rock pieces changed at the border. The trims cut nothing there. I did not compare them with the original, whose geometry I do not have: compare the drawn walls with the plateau picture."}]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Surveyor report, 132/0, r0

**The cover does not pass, and no honest trim can make it pass.** The walkable data is wrong and has to be made again.

## The fault in the data

- `walkable.geojson` holds one piece: 780 yalm2 on a rock ledge at E-3, height 6.5 to 19.5. The whole plateau, 1005797 yalm2, counts as floor no path reaches. The zone has no exits, which may be why (not checked).
- `plateau` has a target of 26.9 square map units, all visible: this says nothing about the map. `below` has a target of 0 and so fails.
- The traced wall lines are broken pieces, probably for the same reason.
- I did not point `below` at the ledge to get a pass.
- Needed: walkable data that starts from a point on the plateau, such as a martello or conflux marker of `brief.md`. Then run the cover and the wall preview again.

## The trims

- `plateau`: as in the original. Only trees are dropped.
- `below`: now shows only the hollow in the rock at I-7. The other eight targets are out: the tunnels and cave mouths have no mesh left, and the Crag of Holla is not there. Its cut is now at a fixed height, -6, in a box round the hollow. The old one stood 2.5 yalm over the target floor and took the height of the ledge at E-3 for the whole map.

## Floor no picture shows

The list has patches of 20 to 24 square map units. At the five I probed, two rock tiles overlap and the lower one is buried. I take the rest to be the same, but did not probe them.

## Unsure of

- Whether people can walk into the hollow at I-7: the data cannot say now.
- Whether the trims still hold once the walkable data is right. Cover and wall lines need a new look then, `tracing` too.
- Rows 2, 3 and 9 of the table: not compared with the original.

There were no remarks and no findings.
""")
