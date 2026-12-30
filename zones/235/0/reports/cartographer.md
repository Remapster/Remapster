# Bastok Markets 235/0, cartographer, round r1 (regeneration ticket)

I went on from the last drawing and changed only what the new remarks and F053 ask for.

## Remarks
- crossing-gate-north, crossing-gate-south: done. Four built walls beside the two stairs, at the points given (wall-23 to wall-26). The stairs stay open from x 1040 to x 1073, and the floor is as it was.
- auction-strip-north, auction-strip-south: done. One short wall across each end of the strip (wall-21, wall-22).
- auction-hall-no-floor: done. The floor inside the house and the line at x 606 (wall-t64e6c) are out. The porch's floor ends at the round front, at x 668 in the middle. The porch, the steps and the walls round the house are as they were.
- auction-hall (2026-12-16): no longer followed, see Unsure.

## Findings
- F056 (r1): fixed. ledge-5 closed the head of the sunken stairs from Firewater Circle to the street by the Goldsmiths' Guild. It was my mistake, from the run of 2026-12-23: no drop stands there. The line is out and the way is open.
- F053 (r0): fixed. wall-tcfad3 runs on the three circles as arcs of radius 27 px.

## On purpose
- The front of the auction house has no wall: the outline of the decorator's gold is its line.
- `svgq reach` finds the strip behind the auction house cut off. The two strip remarks ask for that; the handoff marks it as meant.
- `svgq lint` lists the four free ends of the gates at the stairs. They are meant.
- No room outlines and no door gaps (R-06), so `svgq doors` lists all 14 doors as having no line, as before.
- The road to Port Bastok starts at y 400 (E-02), so F010 is met only in part, as before.

## Unsure
- auction-hall and auction-hall-no-floor disagree, and both stand in the feedback. The first is Akaden's, the second Bev's, and Bev ranks below an editor. I followed the second because it quotes a newer word of Akaden, and R-06 says the same. I have that word only through Bev: an editor may want to confirm it and take the old remark out.
- The porch's front is read from the game map, to about 1 or 2 px.
- As before: whether R-06 also covers the street-level part of the three round shops; the land lines behind the West Gate, which follow the game map more than the data.
- The drops check still lists six short places with no line, the same ones as before this round.
