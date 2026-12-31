# Decorator, map 26/2, r0

There were no remarks and no findings.

## Drawn
- Water: the channel and pool of the fishing cave, between the bank lines, with both plank bridges clear, and on into the east tunnel.
- Altar of the Dawn: two low walls, three step lines, and the altar table in the niche.
- The small boulder in the north caves at (1068, 801), which the game map draws and the floorplan does not have.
- Labels: Breakaway Bridge and Altar of the Dawn, each with a leader as on the game map; Misareaux Coast and Lufaise Meadows, each one name with two arrows.

## Unsure
- The second arrow of each exit is a label entry with an empty text. It composes well here; whether the finished map's links take it is not checked.
- The leader of Breakaway Bridge crosses both ring walls, as on the game map. `svgq.py leaders` reports it.
- The exit names are on one line, not two as printed, so that no grid line runs through them.
- The west tunnel has no water, though the game map tints it faintly: the data has dry floor there.
- Door steps and shop furniture are left out.

# r1

The floorplan now opens the ring hall to the plank stairs up to map 26/1. Added five tread lines on them, as far as the floor shows before it fades, fanned as the planks lie in the 3D view; they are placed by eye. The strip on the west side, down to map 26/3, stays plain: it is a ramp. All else is unchanged, and what r0 lists as unsure still holds.

# Regeneration run of 2026-12-31, r0

There were no remarks and no findings. decor.svg and labels.json are unchanged.

- W-12: the shaft on both sides of Breakaway Bridge is now two brown pits, by the cartographer. The five treads of the stairs up to map 26/1 still end at the new pit line, and none lies on the brown.
- N-02: the data has no teleport and no Elevator to another zone on this map, so no name was added.
- Unsure: the leader of Breakaway Bridge now runs over the brown of the east pit. It is readable, and it follows the game map, so it stays.
- What the earlier rounds list as unsure still holds.

# Regeneration run of 2026-12-31, second ticket, r0

One remark, no findings. labels.json is unchanged; decor.svg has one new shape.

- ramp-drop-arrow (Bev): done. One small red one-way arrow, `ramp-drop.arrow`, points east across the edge between the ramp and the west shaft at (1048, 1168). It is about 22 px long, tail on the ramp, head over the shaft. Pit, ramp and lines are as they were.
- Unsure: the arrow crosses the edge inside y 1164 to 1171, but its head is 9 px high, so the lower wing reaches y 1173 and touches the edge line. Only a shorter arrow would avoid that.
- `svgq.py leaders` still reports the leader of Breakaway Bridge, as before; see handoff `bridge-leader`.
- What the earlier rounds list as unsure still holds.
