# Review of map 71/1, The Colosseum, for the regeneration ticket

The map has both things the ticket asks for. There is no new finding.

- **East gate _jz4 (I-8).** The dashed corridor sides turn 4 px in at x 1114. The way is 14 px wide, y 1017 to 1031, which is the width of the door in the texture map.
- **West gate (G-8).** The ticket does not name it. The cartographer drew it the same way, and the data shows the same narrowing at x 934.
- **Six stands (F008, fixed).** Their sides end at the inner edge of the arena's wall, and the wall is whole.

## Still open

- F009, low, for `compose`: the drop of about 6 yalm from the gallery to the arena has no shadow at its foot (H-06).

## Routes

- Aht Urhgan Whitegate to the arena, by F-8, G-8, H-8: the way is open at its west end, runs under the gallery through the west gate and into the arena. The sides past the exit are solid now, where F004 was closed with dashed ones. In 3D nothing lies over the way beyond the door, so solid is right (E-02).
- Arena to the end of the east corridor, by H-8, I-8: through the gate _jz4 to a wall at x 1192. It is a dead end without a name; a shut double door stands there and the game map names no exit.
- Round the gallery, by G-7, H-7, I-7, I-8, I-9, H-9, G-9, G-8: closed on both sides, and nobody walks on it. The dashes in the corridors are all that shows it lies above them (F009).

## Unsure, for the editors

- **Likeness to 71/2.** That map cannot be seen from here. The piers are judged by the ticket's words and the data, not against wall-19 to wall-34.
- **The label's link.** It is zone 50, which no file here confirms. Please compare it with `exit.whitegate` on 71/2.
- **East corridor.** The game map leaves its end open; ours closes it at the shut door. Not raised.
- **Tone of the gallery.** It has the same colour as the arena. The last review found one step of tone to be 15 yalm here, more than the gallery's 6, so this is not raised.

## Checks

`lint`, `drops`, `doors`, `labels`, `leaders` and `decor-check` found nothing. `reach` lists four separate places, all meant: the arena, the two corridors and the gallery, whose edges cross the corridors above.
