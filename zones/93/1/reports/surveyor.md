# Survey of 93/1, Ruhotz Silvermines, round r0

One trim, `mine`. It shows the big chamber, the round chamber, the two side chambers and the tunnels. The cover passes: 99.7% of the floor is visible, and no patch of 20 square map units or more is missing.

## Why one trim
The mine is one storey. What the data lists as levels 1 and 2 are roofs of sheds, tops of scaffolds, hoist beams, the lift cage's roof and tunnel timbers. I looked at the sheds, scaffolds, hoist and lift in 3D. I judged the tunnel timbers by their mesh, height and place.

## What is removed
- Everything more than 2 yalms over the floor: the ceiling and the shed roofs. At 4 yalms the timbers and roofs hid 5% of the floor.
- The timber props in the tunnels and the two scaffolds, whole.
- The roof and shaft of the lift. Its cage floor and platform stay.

`notfloor` takes the tops of these things out of the count. In five tunnel boxes it also takes the rock crests above 27.2 yalms, which the data counts as floor and which held the cut up there.

## Remarks and findings
None this round.

## Unsure
- Tracing: two wall gaps remain (`wall-gaps` in the handoff). Lower `waist_yalm`, higher `reach_yalm` and lower `shortest_line_yalm` were tried; none was clearly better, so the defaults stay.
- Whether the hoist's dark square is an open shaft.
- Whether sheds, lift, hoist and the four rock columns should be drawn. The game map draws none of them.
