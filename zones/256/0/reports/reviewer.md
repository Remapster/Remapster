# Review r0 of map 256/0, Western Adoulin

All 94 cells looked at. New: two medium findings (the type of Platea Triumphus, the open gate at the avenue's north end) and two low ones (porches of the coalition halls, the end line of the city wall). Still open, all low and for compose: F003, F005, F008.

## The ticket

- **N-03, Platea Triumphus: not done.** No role reran, so `labels.json` still has the type door. Raised, with a spot where the type place fits in two lines.
- Jorius Yett has the type region. Place fits nowhere between the street's wall and the grid line, so region is right. Big Bridge has the type place.
- **compose drawn anew:** ledge-5, ledge-51 and ledge-59 now taper beside their stairs; ledge-38 and ledge-39 do not (F003). The map has no road and no natural ground inside its walls, so those parts of the change have nothing to show here. I saw no trace of a roof.

## Routes

- Ceizak Battlegrounds to the square: C-9, D-8, E-8, F-8, G-8. Clear all the way.
- The square to Eastern Adoulin: I-8, J-8, K-8, L-8, M-9. Clear; the bridge fades early (F008).
- The square to the avenue's north end: H-7, H-6, H-5, H-4. Ends at an opening that is none: raised.
- The avenue to the harbour: H-6, G-6, F-6, F-5, G-5, under the avenue, H-5, I-5, J-4. The floor gets darker downwards, and the heights agree.
- The avenue to the north-west Rala Waterways: G-6, F-6, F-5. Clear.
- Big Bridge to the eastern Rala Waterways: K-8, K-7, round wall-41 and down, K-8. Clear once one sees that the ramp turns back; the dashes under the upper ramp are meant.
- The square to the south: H-10, H-11, H-12, I-12, then the east strip at I-13 and J-12 to the southern Rala Waterways. Clear.
- The square to the Residential Area: H-11, H-12, G-12. Clear.
- The square to the auction house and the Mummers' hall: G-9, G-10, F-10, and H-10, G-10. Clear.
- The square to the Inventors' hall and round to the east street: I-9, I-10, J-10, J-11, K-9. Clear.

## Unsure

- **Platea Triumphus:** in the type place the name lies over the faint rings of steps round the fountain. N-06 wants 3 px from every line, N-03 the largest type that crosses no wall. I put N-03 first, as the ticket asks for it.
- **The gate (H-4):** the game map leaves its gap open, and an earlier handoff kept it so. E-01 in its text of 2026-12-29 asks for the line.
- **Porches:** the game map is faint there, and the outer shape of the halls is right. That is why it is low.
- **Ceizak Battlegrounds (F006):** the grid line still passes between its two lines of text. Accepted before, not raised again.
- **Simulated drops:** `stops.geojson` has many along street walls. I looked at one in 3D, from 880,1262 over wall-7: stone stands at eye level there, so no arrow is due. I did not look at the others one by one.

## Tool reports that are no findings

- `labels`: names over water are where the land has no room; the box of the north-west Rala Waterways touches the coast with an empty corner only.
- `doors`: the doors are those of the four halls, which are gold shapes (R-06).
- `leaders`: the auction house and the Inventors' Coalition cross more lines than usual, as on the game map.
- `reach`: the one island is the way under the ramp at K-8, which is meant.
- `drops`: 25 spots of up to 2.8 yalm, in or beside the halls, at the ends of shop fronts and on the steps round the fountain.
- `decor-check`: the lighthouse stands on the quay wall on the game map too.
