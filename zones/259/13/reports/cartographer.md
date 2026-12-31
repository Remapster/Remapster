# Report, map 259/13, round r0 (regeneration ticket)

## Remarks and findings
- **south-footbridge-ends-dashed** and finding **F001**: done. The two ends of the south footbridge past the side walls (floor-32, floor-33) are marked as covered, so their sides are dashed. The ends of the north footbridge (floor-5, floor-6) had the mark from master already; I kept it. The sides over both chambers stay solid.
- Checked in 3D from above both decks: at all four ends the footbridge goes through a framed opening in the side wall into a covered way.

Nothing else in the drawing changed in this run. In the handoff, the two entries on the footbridges now say that the ends are dashed.

## Left as it was, on purpose
- Lines are ruled straight on whole px, up to a few px from the traced lines.
- The south crossing chamber has no traced walls: its shape is copied from the twin chamber 768 px further north.
- Wall niches, corner posts, the eight square pillars at the corners of the halls, crates, timber stacks and roof beams are left out. The 13 drops without a line that `svgq.py finish` names were there before; the last run put them down to such things, and I did not look at each again.
- `svgq.py finish` names door _77q as having no line: it is the gate to 259/14, and the way is open there as at the other four gates.

## Unsure
- The style guide has a newer rule for caves (E-02 in walls.html, 2026-12-30): there the sides of a way past a passage are solid, and dashed only under a gate, a building or an upper floor. I took it not to apply here, as the walls are masonry and the ways are planks, and followed the remark. If an editor counts the waterways as a cave, all four ends would be solid instead.
- How far the footbridges should run on past the side walls: 32 px here, about 12 px on the game map.
- The four openings in the south hall's deck have no pit mark: the game map gives them the same green as the ground outside the deck. If that ground gets no tint, add `data-pit="1"` to ledge-t70f1d, ledge-t4b015, ledge-t4d3ee and ledge-t9a5c7.
