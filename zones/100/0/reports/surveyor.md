# West Ronfaure (100/0), surveyor, r0

## The trims

- **field**: the whole map. One operation: it drops the trees and dead branches, whose crowns hid 40% of the floor. The city wall, gates, towers and cliffs stay, as the game map draws them. 99.4% of its floor shows.
- **inside**: the floor under a roof, in eight small places: the hall in the wall arm, the two city gates, the arch in the south wall, two cave mouths and two towers. The same trees are dropped, and one cut per place, in a box, takes away what stands more than 3 yalms over the floor. 100% of its target shows. The rest of the map is as in field.

The cover passes. All reached floor shows in one trim or the other, and the list "Floor no picture shows" holds only ground in the south that the remarks south-ground-1 to -4 leave out, and floor nobody reaches.

No floor was taken out of the count: there is no `notfloor`, `scenery` or `exclude`.

## Wall lines

The preview follows the cliffs, the city wall and the stone field walls. On low hillocks and the ends of ridges the lines are broken. I tried shortest_line_yalm 14 and waist_yalm 0.5 and 2; none was clearly better, so the defaults stay.

## Remarks and findings

No findings and no surveyor feedback this round. The run is for ticket #84: can people walk onto the three ridges under the arches? Measured from the height picture, profiles probed across the ridges, the walkable floor and `mg view`. Floor ends at 50 degrees in the data; the way up is the easiest one, on heights smoothed over about 1 yalm.

| ridge (arch, px) | crest over ground | easiest way up | people can walk onto it |
|---|---|---|---|
| north (994, 1107) | 31 to 41 over 21 | about 42 degrees, over the grass saddle at px (1009, 1120) | yes |
| east (1119, 1139) | 31 to 41 over 21 | about 42 degrees, over the saddle at px (1102, 1152) | yes |
| south (1035, 1299) | 26 to 30 over 11 | about 49 degrees | yes by the data, but only just |

The ticket is right that much of this ground is too steep: a fifth of each ridge is over 50 degrees. But the steep parts have gaps: the low rock banks are short, and people walk round their ends. The data counts all three crests as floor that players reach. So no arch has to go for H-03, and the trims are unchanged: no floor is taken out.

## Unsure

- The south ridge. Its way up is about 1 degree under the limit of 50, and that limit is mapgen's, not one checked in the game. With less or more smoothing the figure is 55 or 46.5. If an editor finds that it cannot be climbed, hill, ridge and rock there become one closed outline, and that floor becomes `notfloor`. The other two are at 34 to 48 by the same test.
- The rooms in the two towers: the data says players reach them, but they have doors, and I could not check whether these open. The game map shows only closed shapes.
- The hall in the wall arm has an exit to Northern San d'Oria at its east end (z2sa), so it is a real way in. The game map does not show it.
- The ground east of the city wall is reached by the data; how much of it to draw is open. The ground in the south is settled: the remark south-ground leaves it out.
- brief.md says there is no water at Knightwell. The game map shows a pond there, and so do the pictures.
