# Pso'Xja 9/4, cartographer, round r0 (regeneration)

One remark to carry out, elevator-rooms-one-door. No open findings.

## elevator-rooms-one-door: done

Three doorways are closed with the wall line of the room, straight across the gap:

- (890, 1056), east side of the west elevator room: wall-ta59f2 now runs through; wall-7 is joined into it.
- (1184, 1030), north side of the east one: wall-t4307d now runs through; wall-t139bf is joined into it.
- (992, 1158), north side of the south one: wall-t2fb46 now runs through; wall-6 is joined into it.

The short neck in front of each stays as floor. Still open, 10 px wide: (864, 1030), (1158, 1056), (1018, 1184), and both doorways of the north elevator room, (1030, 864) and (1056, 890).

I looked at the three in 3D from the neck and from inside the room: each is walled up on both sides. The west room's other doorway, (864, 1030), seen from its neck, has a door leaf.

## Left as it was

Everything else, the round hall with its pit too. The handoff on the lift rooms is brought up to date, and a new entry names the three closed doorways, as the game map draws those ways open.

## Checks

`svgq.py finish`: lint, reach and doors are clear, all 6 doors open. Drops names four steps of 1.1 yalm at -19 to -20 yalms, one in each lift room: those are the shaft bottoms under the cages, which are not drawn (lift-rooms in the handoff).

## Unsure

- In the preview compose lays a faint drop shadow inside the three rooms along the newly closed walls, seemingly because the height map shows the shaft bottoms there and not the cage floor at -16 yalms. There is no drop. I found no way to switch it off in the drawing; the handoff names it for the reviewer (lift-rooms-false-shadow).
- Pit or hole, as in the last run: the data has floor at the foot of the round hall's shaft, but no doorway was seen there, and a floor nobody sees at -16.8 yalms seems to stop a fall. If players can drop in and walk there, change `data-pit` to `data-hole` on wall-te09d0.
