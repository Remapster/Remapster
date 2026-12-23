# Report, r2 of 257/0

There were no remarks and no open findings. The floorplan changed in two places, both at the round bay under the tower at (1108, 1052): the aqueduct's wall is open at the bay's mouth, and the ledge at x 1158 starts further south. The bay now opens to the ramp. Nothing in the decor or the labels had to change. The handoff `bay-wall` is settled and gone.

## Drawn
- Water: the sea on both sides of Big Bridge, and the 14 sunken channels.
- Landmarks: both coalition halls, the library and the auction house in gold; six aqueduct towers; the bridge posts; the statue; the shaft; the castle gate.
- Decorations: lawns and gardens, the planter in the south court, and the lines between the houses, as on the game map.
- Labels: 8 names of the game map and the 3 exits. "Rala Waterways" is not on the game map and stands west of the quay. "Eastern Auction House" moved south of the town, because its printed place crosses the aqueduct and walls. "Coronal Esplanade" is one type smaller. "Residential Area" has two lines, left of the shore line.

## Unsure
- `sea-wider`: water.webp stops 36 px from the town and at the bridge, but the texture map and the 3D view show open sea up to the quay walls and the rocks, and the game map draws it there. The sea is drawn along the whole west shore up to the drawn shore lines, about 160 px wide, and compose fades it.
- `residential-gold`: The game map fills the building of the residential exit in gold (915 to 966, 1373 to 1499). It is not filled: people walk its floor to y 1436, and the style guide wants nothing drawn past that exit.
- `item-shop-gold`: The game map fills the item shop's portico in gold. In the data most of it is walked floor, open to the ramp, so it stays plain floor.
- `auction-gold`: The Eastern Auction House is gold only at x 1056 to 1074. The game map fills from x 1033, but the strip to 1056 is an arcade people walk in.
- `tower-fill`: The tower bases have a paper fill, so that the aqueduct's walls do not run through them. decor-check lists them, the bridge posts, the library, the auction house and the castle gate for lying on walls: that is meant. The fill of the tower at (1108, 1052) leaves out the ramp's round bay.
- `castle-gate`: The closed gate at x 1445 is drawn as two pillars with a line between them. The game map has only two faint lines there. It explains why nobody walks east of it.
- `shaft`: The game map gives the square shaft at (1052, 1052) the tone of water. The data has no water there, so it is an outline only.
- `leaders-as-printed`: The leaders to the cafe and the two coalitions follow the game map's own and cross more lines than the proposed rule allows. The cafe, the library and the auction house have no room in the data, so their leaders end on the building.
- The arrow of the Residential Area stands 129 px from its label; nearer, the label would cross the shore line or lie on water.
