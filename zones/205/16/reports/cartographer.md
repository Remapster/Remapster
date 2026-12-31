# Report, map 205/16, regeneration run, round r0

## Remarks
- tunnel-drop-i4: done. The ledge crosses the tunnel at I-4 along the points given (`ledge-910`). The floor stays one shape.
- tunnel-drop-i11: done. The ledge crosses the tunnel at I-11 along the points given (`ledge-911`). The floor stays one shape, and the shelves east of it have no line.

There were no open findings.

## Changed beyond the remarks
- The ring round the crater is closed at its west and east dips (G-8, I-8). The last run left them open and was unsure. The north side of each is a rock face of about 6 yalms, and `stops.geojson` has unseen walls that stop people both ways on the north and the south side. Each dip has a ledge on the north and a wall line on the south (`ledge-912`, `ledge-913`, `wall-914`, `wall-915`). The nooks between are out of reach, so their walls are paler. The north and south halves of the ring no longer join on this map.
- The handoff said people drop into the crater from the ledge. The data says otherwise, so the text is corrected. The crater's drawing is otherwise the same.

## Left as it was
- The two pits at E-10 stay holes, as the earlier review kept them. The data now has unseen walls round them, which speaks for pits (W-12). That is a question for the editor.
- Short drops of 1.5 to 2.8 yalms at J-11 and F-8: shelves and shoulders along the walls. No line.
- A drop of 19 yalms in `stops.geojson` at H-6 (1020,770): the 3D view shows no opening in the floor there, so it has no line.

## Unsure of
- Whether people can pass the two dips of the ring. It comes from the data and the heights, and was not tried in the game. The game map draws the ring whole.
- Whether people can drop into the pits at E-10.

## Checks
- lint is clean. reach has only places the handoff says are meant.
- doors still names `_5p4`, a box in mid-air over the crater with no wall. drops still lists places with no line, the tallest in the crater's middle; the list was not gone through one by one.
