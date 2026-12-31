# Report, review r0 for the regeneration ticket, map 30/1

All 41 cells looked at. The three changed remarks are followed, F008 is fixed, and there is no new finding. F005 stays open for the editors.

## For the editors

- **F005, exits.** Two zone markers (zones 31 and 25) stand off the floor and exits.json is empty. Are they exits of this map, and where do they belong?

## The walk: Routes

The map has no exit or passage, so the walk starts on the largest floor and follows the jump lines.

- **Big island, west to east**: from H-10 by H-9, over the ring in H-8, by I-8, I-9, I-10, J-9 and K-9 to L-8. Open all the way. The narrow way at (1080, 1046) looked nearly shut; heights and texture show level ground there.
- **Big island to the pale islands**: jump lines from G-10 to the mound's island (with the key), from J-10 to wall-42, from K-10 to wall-43 and from L-8 to wall-40. Each reads as a way across the gap.
- **West valley to the pale islands**: jump lines from F-8 to wall-35 and from G-9 to wall-36. The data calls this valley out of reach, but the jumps lead there, so its full lines are right.
- **West valley to the lower north valley**: from G-8 by the dashed tunnel in H-8 and H-7 to G-7. Both mouths are open.
- **Lower to upper north valley**: closed at (914, 841). The pale lines beyond say why.
- **Big island to the north-east land and the bay's shelf**: closed at (1484, 982) and by wall-12 and wall-13; the pale lines say why.

## Unsure

- **The jump lines.** jumps.json is not in my folder. I saw six lines and one key, but could not check their number or places against it.
- **The key at (950, 1226)** covers a few px of the coast's corner. compose sets it at the line's end, as E-14 asks, so I did not raise it.
- **wall-12, wall-13 and wall-32** are short full lines between pale ones. The remark keeps all other walls full, so I left them.

## The tools' lists

- **lint**: 11 loose ends, all open ends in the north where the data stops.
- **reach**: 6 islands, all meant.
- **drops**: 31 beside walked floor. The tallest are the tunnel's mouths; I followed up none of the others singly, as the cells show the coast and hill lines closed.
- **doors, labels, leaders, decor-check**: nothing.
- **stops**: 129 unseen walls and no drop, so no red arrow is missing.
