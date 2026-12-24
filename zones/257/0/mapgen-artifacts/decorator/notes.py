import json
H=[
("sea-wider",["reviewer"],"water.webp stops 36 px from the town and at the bridge, but the texture map and the 3D view show open sea up to the quay walls and the rocks, and the game map draws it there. The sea is drawn along the whole west shore up to the drawn shore lines, about 160 px wide, and compose fades it.",[544,440,994,1600]),
("residential-gold",["reviewer","cartographer"],"The game map fills the building of the residential exit in gold (915 to 966, 1373 to 1499). It is not filled: people walk its floor to y 1436, and the style guide wants nothing drawn past that exit.",[915,1373,966,1499]),
("item-shop-gold",["reviewer","cartographer"],"The game map fills the item shop's portico in gold. In the data most of it is walked floor, open to the ramp, so it stays plain floor.",[1248,872,1274,926]),
("auction-gold",["reviewer"],"The Eastern Auction House is gold only at x 1056 to 1074. The game map fills from x 1033, but the strip to 1056 is an arcade people walk in.",[1031,1270,1074,1372]),
("tower-fill",["reviewer"],"The tower bases have a paper fill, so that the aqueduct's walls do not run through them. decor-check lists them, the bridge posts, the library, the auction house and the castle gate for lying on walls: that is meant. The fill of the tower at (1108, 1052) leaves out the ramp's round bay.",[1067,1017,1149,1088]),
("castle-gate",["reviewer"],"The closed gate at x 1445 is drawn as two pillars with a line between them. The game map has only two faint lines there. It explains why nobody walks east of it.",[1437,1148,1453,1236]),
("shaft",["reviewer"],"The game map gives the square shaft at (1052, 1052) the tone of water. The data has no water there, so it is an outline only.",[1039,1035,1064,1068]),
("leaders-as-printed",["reviewer"],"The leaders to the cafe and the two coalitions follow the game map's own and cross more lines than the proposed rule allows. The cafe, the library and the auction house have no room in the data, so their leaders end on the building.",[620,400,920,1800]),
]
json.dump([{"id":i,"for":f,"text":t,"applies_to":{"box":b}} for i,f,t,b in H],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report, r2 of 257/0

There were no remarks and no open findings. The floorplan changed in two places, both at the round bay under the tower at (1108, 1052): the aqueduct's wall is open at the bay's mouth, and the ledge at x 1158 starts further south. The bay now opens to the ramp. Nothing in the decor or the labels had to change. The handoff `bay-wall` is settled and gone.

## Drawn
- Water: the sea on both sides of Big Bridge, and the 14 sunken channels.
- Landmarks: both coalition halls, the library and the auction house in gold; six aqueduct towers; the bridge posts; the statue; the shaft; the castle gate.
- Decorations: lawns and gardens, the planter in the south court, and the lines between the houses, as on the game map.
- Labels: 8 names of the game map and the 3 exits. "Rala Waterways" is not on the game map and stands west of the quay. "Eastern Auction House" moved south of the town, because its printed place crosses the aqueduct and walls. "Coronal Esplanade" is one type smaller. "Residential Area" has two lines, left of the shore line.

## Unsure
"""+"".join(f"- `{i}`: {t}\n" for i,f,t,b in H)+"- The arrow of the Residential Area stands 129 px from its label; nearer, the label would cross the shore line or lie on water.\n")

json.dump([],open('out/replies.json','w'))
