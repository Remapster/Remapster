# 151/5 Castle Oztroja, round r0 of the regeneration ticket

One finding was open (F001), no remarks. The ticket asks for the style guide of today.

- F001, fixed: the dashed north wall of the garden's west passage reaches the wall at (966, 1050). The south one now reaches (956, 1061) too.
- Floors (F-01): the garden is natural ground now. The island and its bridge are a piece of their own, laid.
- Walls (W-01, W-04): all stay built, also round the garden, where 3D shows laid masonry. The towers' lines end on the wall they stand at; they were 1 px short.
- Pool (S-04): the shore lines are taken out, as the edges of ponds inside the floor are the decorator's. The hole for the water is unchanged.
- Exits (E-02): the floor past the north-west and south passages is 4 px longer, so that at least 32 px lie beyond the data. The west passage is dashed beyond the map, as its corridor is vaulted.
- Holes and pits (W-11, W-12): none on this map, so no marks.
- Heights (H-01): the heights set by hand are cleared. The garden is the main floor now, the gallery lighter.
- Labels are the decorator's.
- Left as they were: gallery, towers, corner chambers, east room, the 14 px wide bridge east.

`svgq.py finish`: lint, reach and doors are clear. It lists 37 drops without a line; I did not look at each. The largest lie where the palms' crowns are, others at palm trunks and the garden wall's foot, which are left out on purpose.

Unsure:
- Whether the foot of the garden wall, faint on the game's map, should be dashed in under the gallery (F-07). I left it out: it would run along the towers' fronts.
- Whether the island is laid or natural; the data does not say. Drawn as laid.
- Until the decorator draws the pool, its hole has no edge in the preview.
