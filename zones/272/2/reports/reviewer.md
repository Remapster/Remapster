# Review r0, map 272/2 (Dho Gates), regeneration ticket of 2026-12-31

All 21 cells were looked at on the finished map. No fault in the drawing found, and no new finding. F001 (low, for `data`) stays open with a narrower question.

## The ticket

The ticket asks for the name "Ra'Kaznar Inner Court" at the teleport in G-10. **The map does not have it.** The decorator left it out on purpose, and I agree on the data as it is: the brief marks (866,1314) as "Teleport from", arrive only, and N-02 gives places of arrival no name.

The decorator added "Foret de Hennetiel" in G-6, which the ticket does not ask for. N-02 does: the brief marks (925,727) as "Teleport to", leave only. The name is clear of the walls and the grid line above it.

## Unsure

- **The direction of the G-10 teleport.** The brief says arrive only, but the marker there is called `zone_to`, with zone 276. I cannot settle this from the files. If people can leave there, the ticket is right and the name is missing. An editor has to check it in the game (F001).
- The direction of the G-6 teleport rests on the brief's table alone, which is marked "set by hand, not exact".

## Routes

- North teleport (G-6) to the middle hall (G-8) by the west bend: G-6, G-7, F-7, F-8, G-8. Clear.
- North hall to the middle hall by the east side: H-6, I-6, I-7, H-7, G-7. Clear; the dead end in J-7 is closed, as on the game map.
- Middle hall to the south hall by the west: G-8, G-9, F-9, G-9. Clear; the dead end in F-10 is closed.
- Middle hall to the south hall by the east: H-8, I-8, I-9, I-10, H-10. Clear; the dead end in J-9 is closed.
- South hall to the arrival point: G-10. Closed end without a name; a player cannot tell from the map why it is there. See F001.

## Checks

- lint, reach, doors, labels, leaders and decor-check are clean; reach has one place that the cartographer's handoff explains.
- The drops check lists 14 rock steps of up to 1.6 yalm. Most are about 1 yalm long. I did not look at each one; the cartographer's handoff calls them bulges at the foot of the walls, and the cell pictures show nothing against that.
- The six unseen walls in `stops.geojson` lie at the mouths of the six ponds, where the map has its shore lines.
