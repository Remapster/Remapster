# Report, map 259/14, round r0

There were no remarks and no findings.

## Drawn
- One floor, L0: the timber decks, five chambers and two halls, straight and on whole px, taken from the walkable floor and the traced lines.
- Two sets of walls, as on the game map: the edge of the decks, and the outer stone wall of the channel.
- The three passages (259/4, 259/13, 259/5) are open, with a short piece of floor past each.

## Changed or left out on purpose
- The floor runs through at the two drawbridges (_p7r, _p7s); the traced cross lines there are gone.
- The deck edge goes on behind crates and barrels, where the traced lines had gaps.
- Pillars, buttresses, crates, ceiling beams and the small notches at the arches are left out.
- Door _77w lies off the map and is ignored.
- The game map's bar at each gate is not drawn, as the passages are open.

## Unsure
- The channel. The game map tints it green, but the data has no water, only bare stone. It is left plain, without a pit mark; without a colour it looks like the land outside. The decorator and the reviewer decide.
- At the arches the channel wall runs only about 7 px from the deck edge. That is the true shape, but the two lines stand close together.

## Checks
- `svgq.py finish`: lint and reach are in order. It still names two things.
  - Door _77w, which lies off the map.
  - Drops with no line. The 10.7 yalm ones are the ends of the two drawbridges, open on purpose. The others on the decks are 2.4 yalms or less; by their place they are crates, barrels and timber. I did not look at each one in 3D.
