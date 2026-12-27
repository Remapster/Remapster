# Pso'Xja 9/16, survey, round r0 of the regeneration

The trims are unchanged. The ticket asks for today's style guide; I checked both trims against it, and nothing in it asks for another cut. The changes are in `handoff.json`.

## Trims
- `halls`: three square rooms, the corridors, and the walkway, bridge, ring platform and balcony of the round hall, all near height 0. Everything above 3 yalms is cut. The hall floor 16 yalms down is dropped: with the same paving, the walkway could not be told from it.
- `shaft-floor`: the floor of the round hall at -16. Everything above -10 is cut.

## Not floor
- Wall mouldings (4 to 6), ceiling ledges (14) and the ledge under the dome (18). No stair or ramp to them was seen; reach was judged from the pictures and data, not in the game.
- Collision sheets at -0.8 and 0.1 in the open air of the round hall. Looked at again in 3D: nothing is drawn there.

## Cover
Passes: halls 0.981, shaft-floor 0.9995, whole floor 0.985.
- halls is close to the limit of 0.98, and passes only with the collision sheets marked notfloor (0.822 with them counted, in the run of 2026-12-22). Most of what is left empty is four corners of the 0.1 sheet around the ring platform.
- "Floor no picture shows" lists three places. All are the sheets, ledges and mouldings above.
- The shaft-floor target also takes in thin ledges of the lift frame (-5 to -8). The cut removes them; the cover counts them visible because of the floor below.

## Corrected in the handoff
- `lift-hole`: the lift does have a mesh. It rests at about -33, outside this map's data. The last run said there was none.
- `shaft-kerb` (new): the four arcs round the shaft are parts of one closed low kerb, not of the lift's frame.
- `parapets` (new): the walkway and balcony have parapets and the bridge has kerbs, so nothing points to a one-way drop.

## Remarks and findings
None for the surveyor this round.

## Unsure
- Whether the collision sheets can be stood on, or the parapets jumped, in the game.
- Zone lines z09s and z09w cross the loop corridor at x 284 and lead to Pso'Xja itself. Seen in 3D from the north one, the corridor runs on with no gate or end. Their purpose is not known.
