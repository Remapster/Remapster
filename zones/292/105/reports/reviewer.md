# Review r0, map 292/105 (Reisenjima Henge)

One finding, for `compose`: the map still has no title. The drawing itself has no fault: one long arena on natural ground, with one closed rim and a bamboo wood all round it.

- **The remark `ticket-2026-12-31` is followed by its second way.** It lets the wood stay whole if the handoff says so, and the handoff `title-beside-the-wood` does. I agree with the reason: a 3D view to the north shows the bamboo closed from side to side, and the editor's remark `bamboo-round-the-rim` wants it all round. `decor.svg` is the same file as in the last review.
- **The title would fit without a gap in the wood.** Measured on the finished map, with 16 px kept from every plant and line, 80 % (558 x 105 px) fits top left, top right and bottom left. 100 % and 90 % fit nowhere. Bottom right, which the handoff names too, is taken by the compass as the map stands. This does not agree with what the ticket quotes from `title.json`, so the title's placement is to be checked.
- `svgq.py finish`, `decor-check`, `labels` and `leaders` report nothing but the closed arena, which a handoff says is meant (T-06).
- The bank outside the rim has no floor. It rises to about 15 yalms and nobody gets to it, as the handoff `bank-is-no-floor` says.
- The rim's lines are as in the earlier runs (`drawing.svg` is the same file), so the first run's measurement still holds: 1.4 px on average from the edge of the walkable floor, 12 px at most. I did not measure again.

## Routes

The map has no exits, passages or named places, so I started on its only floor.

- North end to south end: H-3, H-4 to H-12, H-13. Open all the way, nothing across it. Nothing raised.
- Round the rim: G-3 to G-13, H-13, I-13 to I-3, H-3. Closed all round; no spot reads as an opening, and the wood shows why the arena ends. Nothing raised.

## Unsure

- **Why the title is missing.** The title's program and `title.json` are not in this folder. It may keep more distance than 16 px, or look only at some places along the edges.
- **Maps 292/104 and 292/106.** The remark `bamboo-round-the-rim` names them as the pattern. They are not in this folder, so the wood's depth and density are not compared (T-07, Z-01).
- **The rim itself.** It is an unseen wall, known from the walkable floor. Nobody is known to have tried it in the game.
