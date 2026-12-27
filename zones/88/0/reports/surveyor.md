# Survey of 88/0, North Gustaberg [S], round r0

This run is for the ticket of #350: on an alternate, what lies behind a closing is left out (E-11). The map is an alternate of 106/0.

## Trims

`trim.json` is unchanged. The ticket asks for changes to the drawing, not to what the pictures show.

- `land`: the whole land from above, with cuts over the three cave mouths at K-3 and K-6, the gate to Grauberg [S] at F-7 and the gate to Bastok Markets [S] at J-9.
- `gorge`: the foot of the gorge, a cut at the fixed height of -88 yalm.

`land` still shows the ground behind the closings. I did not remove it: that would change the pictures under every later role, and the handoff says what to leave out.

## Closings

I checked each in 3D and against the reached floor. Positions are in map units.

- E-7: a palisade across the whole way at y 211.4. The land north of it goes, with the hut at (144, 202).
- E-11: a shut stone gate at y 363. The land south of it goes, down to the former exit at E-12.
- H-11: a shut stone gate at x 241. The land east and south of it goes.

They are in `handoff.json` as `closed-e7`, `closed-e11` and `closed-h11`, in place of `closed-gates`, which said only that the ground goes on.

## Cover

It passes: `land` 99.8 %, all reached floor 99.8 %. The pass of `gorge` is formal only: nobody reaches the gorge, so one ground tile elsewhere is measured in its place.

Floor no picture shows: two patches where nothing is drawn, and the hilltop over the cave to Grauberg [S], which `land` cuts away. They are as in the last run.

## Remarks and findings

None for the surveyor.

## Unsure

- Whether E-11 also takes out the gorge. Nobody can get there and its exit at C-8 is gone, but no gate, wall or palisade shuts it off from the land above. I left it as it is, drawn with paler lines (F-03). See `gorge-unreached`.
- That the exit at C-8 was the gorge's only way in is my inference: I have no data of the original here.
- I looked again only at the three closings and the gorge. The rest of the handoff is from the last run.
