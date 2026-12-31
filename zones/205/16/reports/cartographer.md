# Report, map 205/16, regeneration run, round r1

## Remarks
- tunnel-drop-i4: done. The ledge crosses the tunnel at I-4 along the points given (`ledge-910`). The floor stays one shape.
- tunnel-drop-i11: done. The ledge crosses the tunnel at I-11 along the points given (`ledge-911`). The floor stays one shape, and the shelves east of it have no line.

## Findings of round r1
- F005: fixed. The two holes at E-10 are pits now, and the walls of their side caves are paler, as nobody gets there.
- F006: fixed. The bank in the corner at J-11 has its ledge (`ledge-916`), with an open west end.

## Changed beyond the remarks
- The ring round the crater is closed at its west and east dips (G-8, I-8). The last run left them open and was unsure. The north side of each is a rock face of about 6 yalms, and `stops.geojson` has unseen walls that stop people both ways on the north and the south side. Each dip has a ledge on the north and a wall line on the south (`ledge-912`, `ledge-913`, `wall-914`, `wall-915`). The nooks between are out of reach, so their walls are paler. The north and south halves of the ring no longer join on this map.
- The handoff said people drop into the crater from the ledge. The data says otherwise, so the text is corrected. The crater's drawing is otherwise the same.

## Left as it was
- Other short drops at J-11 and F-8, but for the bank of F006: narrow shelves and shoulders along the walls. No line.
- A drop of 19 yalms in `stops.geojson` at H-6 (1020,770): the 3D view shows no opening in the floor there, so it has no line.

## Unsure of
- Whether people can pass the two dips of the ring. It comes from the data and the heights, and was not tried in the game. The game map draws the ring whole.
- Whether people can drop into the pits at E-10: the data says no, and it was not tried in the game there.

## Checks
- lint names one loose end, the west end of `ledge-916`, which stays open as F006 asks. reach has only places the handoff says are meant.
- doors still names `_5p4`, a box in mid-air over the crater with no wall. drops still lists places with no line, the tallest in the crater's middle; the list was not gone through one by one.
