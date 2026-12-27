# Uleguerand Range, 5/0, round r0

First round: no feedback, no findings.

## The trims

- **surface**: the open snow fields, as the game map draws them. Only the conifers are removed, as their crowns hide the lowest field. `city_shortest_line_yalm` is 8: it takes the surface from 1567 lines to 1128, nearly all of them short strokes on the backdrop crags.
- **tunnels**: the ice tunnels under the fields and through the rock, with the way out to Xarcabard. Everything more than 3 yalm over their floor is cut. Fixed cuts open two parts the data counts as unreached: the lowest storey inside Thousandfall Ridge, and the tunnel from Bearclaw Pinnacle south and to exit z05c.
- **ridge-middle** and **ridge-upper**: the two storeys above that inside Thousandfall Ridge. The storeys cross over each other, so one picture cannot show them all. Each cut lies between the floor and the ceiling of its piece of tunnel, which is why there are many.

## Cover

It passes: surface 99.1%, tunnels 99.7%, all reached floor 99.2%.

The 99.9% of the two ridge trims says little. A target cannot be unreached floor, so theirs is only the field at the foot of the falls. I checked the ridge tunnels by eye.

Of "Floor no picture shows", the two patches said to cross like a bridge are left out. The one at 1308,1102 px is high snow ground beside the field, seen in 3D. The one at 590,937 px I did not look at in 3D. The 37 others are unreached; from their place and height I take them for ground under the backdrop crags, and did not look at each.

## Unsure

- Whether the ridge tunnels are to be drawn, and with paler lines or not. The data says nobody reaches them, but they have mouths in the falls, with the boxes _051 to _057 there.
- Whether the snow falls at Thousandfall Ridge are floor. The data has none there; the game map draws the land through.
- Why the data stops at (276,238) in the Bearclaw Pinnacle tunnels: the tunnel plainly goes on.
- The field edges are traced only in pieces. `waist_yalm` 0.5 and `reach_yalm` 4 did not help.
