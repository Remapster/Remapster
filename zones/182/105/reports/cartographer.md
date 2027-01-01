# Report of the cartographer, map 182/105, round r0 of the regeneration ticket

## Remark ticket-2026-12-31 and finding F001: done
- Checked first: the texture shows sand at all three places. They are now natural floor, cut out of the laid floor, with an uneven edge and no new wall line: `floor-2` near (620,770), `floor-3` near (835,750), `floor-4` near (625,1262).
- In the composed preview they read as ground, not as holes, so they stay. `floor-2` is the weakest: it lies free in the paving and its colour is close to the land outside. The preview has no trees or bushes, which will help it.
- The sister arenas 182/103 and 182/110 are not in my folder, so I could not compare with them.
- No wall was changed.

There is no game map. Shapes come from the texture and height maps, the floor data and the 3D view.

## What is drawn
- Four platforms joined by four walkways in a closed ring, all on level 0.
- One wall line along the inner foot of the parapet. It is uneven where the parapet is broken away and sand lies at the edge.
- Five walkways that break off in the air, each closed with a ragged line.
- The floor as laid stone, but for the three large patches of sand.

## Left out on purpose
- The second traced line, on the outer edge of the parapet, and the floor data beyond the parapet in the north.
- The outlines of the five pillars, the three rock spikes and the bushes.
- The scenery islands that the surveyor removed.
- The smaller patches of sand, near (660,640), (1200,1094) and (1175,1150), and the strips at the breaks: they stay laid floor, as F001 allows.

## Unsure
- What one sees in the open middle of the ring. It is drawn as open sky, without a fill; the handoff asks the editor.
- Whether `floor-2` still reads as ground to others once the decor is on.
- The east edge of `floor-4`, between y 1255 and 1290: a floating rock hides part of it in the texture map, so it may be a few px off.
- Whether the five pillars should have an outline: they are just under the size of W-08.
