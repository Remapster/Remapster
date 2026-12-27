# Yughott Grotto, 142/2: cartographer, r0

A run for the regeneration ticket: bring the drawing to the style guide of today. There were no remarks and one finding.

**F001, fixed.** The pillar at (876, 921) is roundish and uneven, on the edge of the hole in the texture map.

**Changed for the style guide.**
- Walls: the other pillar and two of the low rocks had the same corners from the tracing; they are redrawn on the edge of the rock (W-01). The styles in the file are those of today's tokens.
- Side tunnels: the five that nobody reaches have paler lines (F-03).
- Exits: the west way runs 8 px further, to where the game map lets it fade. The end of the south way is cut at a slant, to get rid of a stray dash across it (E-02).
- Holes and pits: there are none. Each gap in the floor is a rock pillar, so nothing has a mark (W-11, W-12).
- Floors: all natural ground, as before.

**Left as it was.** The cave walls, the six side tunnels people can walk into, the rocks at (1044, 1002) and (1239, 1043), and what lies past the exits. Two pillars of about 5 square yalms and one hump have no line (W-08).

**Checks.** `lint` finds nothing and all exits are reached. The drops without a line that `svgq drops` lists were looked at by their positions: they lie past the exits, or beside a line already drawn. Labels are the decorator's.

**Unsure.**
- The ways past the exits have dashed sides, as compose judges that rock lies over them. The whole cave lies under rock, and the game map draws these sides like its other walls. `data-covered="no"` would make them solid.
- Whether the editors want the eleven side tunnels, which the game map does not have.
- Whether the four low rocks need their ledges.
