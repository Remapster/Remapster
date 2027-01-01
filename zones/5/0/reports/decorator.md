# Decorator, map 5/0 Uleguerand Range, round r0 (2026-12-31)

decor.svg and labels.json are unchanged: all three remarks were already drawn in the last run. I made the preview anew on the present floorplan and looked at every part of the map beside the game map.

## Feedback
- tunnel-drops, in place since the last run, checked: five small red arrows (0.3 of the stencil) at K-5, L-8, I-7, K-11 and H-9, at the places and in the directions given. No line across the ways.
- z05c-arrow, in place since the last run, checked: the arrow of exit z05c runs from (1196, 944) to (1234, 944), with the head of all exit arrows.
- bearclaw-pinnacle, in place since the last run, checked: six joined peaks with shaded sides, about x 1093 to 1231 and y 1085 to 1204, the highest at (1160, 1085). The name of z052 is gone and its arrow stays; the names of z054 and z05a stay.

## Changes on master
- The eight small hollows are out of the floorplan (small-hollows-out). No decor stood on them, and nothing was drawn in their place.

There were no open findings for the decorator.

## Reports of the tools that stay
- `svgq labels`: 1 of 7 not OK. The name of z056 stands in a gap only a few px wider than its letters; in the preview they touch no line.
- `svgq leaders`: 1 of 1 not OK. The leader of Thousandfall Ridge crosses three solid lines and two dashed ones, more than the rule allows. A covered way lies between the name and the ridge.
- `svgq decor-check`: OK.

## Unsure
- The tone of the snow falls has a hard, stepped edge again in this preview, though F007 is settled. It is not from the decor; it is in the handoff for the reviewer.
- The shaded sides of Bearclaw Pinnacle are paler than those of the other mountains (F011, open for compose). tokens.css still has no class for the darker wash.
- The heads of the small red arrows touch or nearly touch a dashed side, as the ways are only 8 px wide.
- Whether the drops inside Thousandfall Ridge need small arrows of their own. No remark asks for them.
