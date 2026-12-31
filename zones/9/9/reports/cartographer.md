# Pso'Xja 9/9, regeneration run of 2026-12-31, round r0

The map now shows only the three groups of rooms, north, east and west, with their corridors up to the coloured portals.

- Remark cartographer:corridors-fade-behind-portals: done.
  - Left off: the round hall, the south square room, the southwest double room with the corridor to Beaucedine Glacier, and the outer bends of the three loops.
  - The nine corridors keep their floor and both side walls up to the portal. Behind each lies a piece of floor on `context`, as wide as the corridor and 48 px long, with `data-covered="no"`, at the places the remark gives. In the preview all nine fade out, with solid sides.
  - The three groups are not joined. `svgq.py reach` reports six exits for that; the handoff marks them as meant.
- Remark cartographer:narrow-doorways: still holds. The nine doorways stay where they were, 10 px wide, with walls beside the opening.
- Traced lines: the side walls run straight to the portal, past the half columns and over the last 6 px that the new trace lacks. Every traced line has a drawn line along it.
- Known difference from the game map: it draws all that is left off here, and the doorways at full width.
- For the decorator: the coloured waves at the nine portals, and the name and arrow of Beaucedine Glacier, which have no way under them now.

Unsure:
- Whether the fade looks right with the coloured waves on it: the preview has none yet.
- In the preview the fades look shorter than their 48 px: they are nearly gone about 10 px before the end. That is how compose fades; the floor has the length the remark asks for.
