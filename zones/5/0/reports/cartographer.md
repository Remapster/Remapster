# Uleguerand Range, map 5/0, round r0

## This round

- small-hollows-out: done. The eight small hollows, wall-25 to wall-32, are out, with their pit marks and their holes in floor-5 and floor-6. The floor runs on over all eight places. The eleven round holes, wall-14 to wall-24, are as they were.
- F010 asked for the same eight to be drawn 12 px wide. The remark is newer and goes before it, so they are out and not wider.
- ridge-tunnels-full: done in the run of 2026-12-30, and it still holds: no line has `data-unreached`.
- The handoff entry on the ice cracks now says that the hollows are left out on purpose.

Nothing else changed in the drawing.

## What the drawing holds

- The snow fields, from the walkable floor, simplified to the outline of the game map. The ledges inside them are the traced lines, joined to the field edges.
- The ice tunnels, which the game map leaves out except for their mouths: covered ways with dashed sides. Under a field only the dashed sides show.
- Eleven holes that drop into the tunnels.
- The seven exits to Bearclaw Pinnacle and Xarcabard.

## On purpose

- The falls of Thousandfall Ridge are floor, though the data has none there: the game map draws the land through. Only the cliff at their foot has a line.
- The foot of the falls ends beside the two mouths of the tunnel round the ridge, so that these open onto the low fields.
- Tunnel lines are regularised to straight runs with cut corners; the real walls wander by a pixel or two.
- Traced lines of the crags outside the fields, small rocks and one-pixel posts are left out.
- z054 and z056 have no floor past the exit, as it would lie over the field.

## Checks

I compared both western fields before and after, and looked at the whole preview. `svgq.py finish` lists the same loose ends, cut-off spots, doors and drops for the old and the new drawing. I did not go through them again one by one.

## Unsure

- Three storeys in one place are hard to read, and at full strength the dashes stand out more over the falls.
- The Home Point at about (848,1103) comes from the remark; the brief's markers do not list it.
- Whether the top of the falls needs a line too.
- The floor colour changes abruptly halfway down the falls, because the data has no walkable heights there. F007 counts this as fixed in the last review, but my own preview shows the hard edge again, at about x 710 and y 1205, with the old drawing as well as the new one. So this round did not cause it. Please look at it on the finished map.
- Whether the tunnel south of Bearclaw Pinnacle can be walked through: the picture says yes, the data says no.
