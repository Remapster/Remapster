# Pso'Xja 9/4, cartographer, round r0 (regeneration)

The ticket asks for the style guide of today. No remarks and no findings to answer.

Changed, all in the round hall:

- Holes and pits (W-12): the open shaft round the lift is now a pit, one closed wall line along the hall wall, the four ledges, the bridge and the platform. Before, its foot at -32 yalms was drawn as lower floor; that floor is taken out.
- Lift (E-10): the platform is plain. The second circle inside it is taken out.

Checked against the guide and left as it was:

- Walls: all built and straight, as all ground here is laid stone (W-01, W-02). Doorways have their true width, 10 px (R-06).
- Floors: laid floor everywhere (F-01). The squares are floor with walls, not rooms (R-02).
- Exits: the map has no exit to another zone. The five lifts are the ways to maps 9/0 and 9/3; no way runs on past the edge, so `context` is empty. The other ways to 9/3 in the brief lie 12 to 16 yalms higher or are doors of that map.
- Labels are the decorator's. The handoff says what E-10 asks for at the lifts.

Left out on purpose: the shaft's wall under the ledges, the short strokes at the pillars, the bare wedges behind the hall wall, the shaft bottoms under the four lift cages.

`svgq.py finish`: all four checks clear.

Unsure:

- Pit or hole. The data has floor at the foot of the shaft, but no doorway leads out of it, and a floor nobody sees at -16.8 yalms seems to stop a fall. If players can drop in and walk there, change `data-pit` to `data-hole` on wall-te09d0.
- Whether both doorways of each lift room are open at this level at the same time. Both are drawn open.
