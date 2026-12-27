# Dynamis - Qufim, 41/0: cartographer, round r0

This run is for a regeneration ticket (#350): what lies behind a closing is left out (E-11). There were no remarks and no findings.

| place | what blocks it | what changed |
|---|---|---|
| F-6, gate to Delkfutt's Tower | roots `zil_in_hani_m` | floor and paler walls behind the gate taken out; the great wall runs across |
| D-5 and E-5, north-west cave | six rocks, `qf_rock1` and `qf_rock2` | floor and paler walls west of (573, 688) taken out; the wall there closes the cave |
| I-11, south-east cave | five rocks, `qf_rock1` and `qf_rock2` | floor and paler walls south of (1136, 1379) taken out; the wall there closes the cave |

The closings agree with where the reached floor of `walkable.geojson` ends, to about 2 px in the caves. At the gate that floor ends 2 to 6 px before the great wall, which stays straight.

**Left as it was.** Everything else, with the height tone's main floor at 20 yalms. The paler plateau ledges stay: nobody reaches them in the original either, so they are not behind a closing.

**Checks.** `svgq finish`: lint, reach and doors are OK. Its drops check is not: it lists 87 drops beside walked floor with no line that it does not find in the original. They were not looked at one by one, as the ticket asks to leave the rest.

**For the decorator.** Stairs and names behind the closings, and the label "Sea of Shumeyo".

**Unsure**

- The game map still shows the south-east cave going on to about y 1425. The drawing stops at the rocks, by E-11.
- The rocks and roots are drawn as a plain wall line; nothing says what they are.
