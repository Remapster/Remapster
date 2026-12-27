# Bibiki Bay, map 4/1: survey, round r0

## This run
The regeneration ticket asks for names of waters at the places of water-names.json, and for the drawn sea to go on under them to the edge of the map. No trim decides either, so `trim.json` and `handoff.json` are unchanged. I ran the cover and the wall line preview again and looked at both trims beside the game map: the results are the same as in the last run. The wall line trials and the first version told of below are from the run of 2026-12-24.

## Trims
- **coast**: the whole shore, the pier and the three tunnels that lead out. Rock is cut only over the tunnels and over the sloping way at the south end. Palms with low crowns and the arch on the pier are removed.
- **undercliff**: the low beach at the south end and the tunnel under the natural bridge. It needs its own trim because the bridge lies over it. The land north of y 300 is removed there, since it gave stray lines at the docks.

A first version cut everything 3 yalms over the floor on the whole map. It passed the cover but sliced the island and the headlands that the game map draws, so the cuts are now limited to boxes.

## Wall lines
`waist_yalm` is 2 on coast. With the default of 1 the west wall had long gaps; with 2 the lines grew from 3434 to 4068 px, with fewer loose ends (131 to 125). 1.5, 2.5 and 3 were worse.

## Cover
Passes: coast 99.99 %, undercliff 99.76 %.
The one patch in "Floor no picture shows" is the ferry deck at the docks, which has no model in the data. It is marked as scenery and so is out of the count.

## Remarks and findings
None for the surveyor this round.

## Unsure
- The ferry deck: that it is a ship is read from its shape, its place at the pier and the ferry marker, not seen in a model.
- Where the north-west and south-west tunnels lead: the brief names no exit or passage for them.
- The tunnel under the bridge ends blind in the data.
