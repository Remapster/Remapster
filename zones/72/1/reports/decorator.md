# Decorator, map 72/1, round r1 (regeneration)

## Findings
- F007: fixed. The door at (1024, 960) has the exit label Zhayolm Remnants above the stair hall, and a short arrow before the door that points at it. The label at (1024, 384) stays.

## Remarks (r0)
- platform-stencil: done. The six old shapes are out. The stencil `teleporter-aht-urhgan` stands upright at (982, 1098), (1066, 1098) and (1024, 1125), each 20 px square instead of its own 24 (ids teleporter-west, teleporter-east, teleporter-south).
- no-drop-low-hall: the arrow one-way-south was already out of the files I was given. No other arrow is drawn, and the ledge line runs on without a gap. The data has an unseen wall along the whole ledge.

## Unchanged
- North stairs (six treads), four large pillars in the main hall, the label Zhayolm Remnants. No water: neither the game map nor the data shows any.

## Unsure of
- The south terrace is now out of reach but has full lines; F-03 would make them paler. That is the cartographer's, see terrace-out-of-reach in the handoff.
- The arrow stands wholly before the door, as its head is wider than the opening. See remnants-door-exit in the handoff.
- Other maps of the zone may have such a door to their Remnants without a name; I see only this map.
