# Pso'Xja 9/7, r0 for the regeneration ticket

No remarks and no findings to answer. The rooms and walls stand where they stood; the drawing was brought to the style guide of today.

Changed:
- Styles: the drawing's own classes now have the values of today's `tokens.css` (walls 3 px, the new floor colour).
- Passage to 9/6 (E-02, E-03): the way past the end is 32 px long, and its sides are solid and fade out, as on the game map. Before, they came out dashed, as if rock lay over the way.
- Openings (R-03, R-06): the line ends at the four doors, the stair corridor's foot and both ends of the east corridor went back 1 px each. The square line ends had left about 7 px of the 10 px door open; now it is about 9.
- Round hall: its circle is made of shorter arcs, so that it comes out rounder in the finished map.

Looked at and left:
- Lift: a plain platform with a ring (E-10), no hole or pit mark. The platform fills the shaft, so no open part is left round it.
- Holes and pits (W-11, W-12): none found in the floor of this map.
- Square chambers: floor with walls, not rooms, as the game keeps none apart here (R-02).
- Dais in the north-east chamber: its ledges stay; the game map leaves it out.
- All ground is laid stone, so all walls are built and straight.
- Labels and stairs are the decorator's; the handoff says where the stairs are.

`svgq.py finish`: all four checks clear.

Unsure:
- whether the ring round the lift should stay, as the game map has none, and whether the other maps of the zone draw this lift in the same way: their drawings are not in the sandbox;
- the height tone was left as mapgen works it out. The stair corridor climbs 16 yalms and hardly gets lighter; `mg tone --highest` could make the climb show more.
