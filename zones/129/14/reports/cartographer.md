# Cartographer's report, 129/14 Ghoyu's Reverie, r0

No remarks and no findings were open.

## Drawn
- One cave floor, natural ground throughout, with natural walls. Shapes come from the height map, simplified by hand; the game map lies a few px off the data.
- Four passages, open, each with about 36 px of floor beyond that follows the tunnel on the neighbouring map: 129/9 west, 129/10 north and east, 129/15 south.
- Five chasms as pits, open to the chamber and closed to a point just past the wall.
- The rims of the sunken shelves beside three chasms, as ledges: they drop 2 to 4 yalm.

## Left out or changed on purpose
- The wide caverns behind the chasms, with their rock pillars. The game map shows only short cracks there. The traced lines of the caverns are left out.
- The two small shelves on each side of the hall's narrow part are drawn as one each.
- The shelf at the northeast chamber's chasm, under 2 px wide, and the two standing rocks.

## Unsure of
- Pit or hole: walkable.geojson counts parts of the chasm bottoms as floor. I took them for pits, as nothing leads out and the bottom looks black in the 3D view. I looked straight down into two of the five.
- How far the chasms should run behind the wall: their points are my own closing, not a shape in the data.
- Whether players can really step onto the shelves; the game may block them.

## Checks
- `lint` finds nothing; `reach` finds all four passages drawn and only the shelves, which are meant.
- `doors` reports _ll3 as "wall through": the tunnel's side wall touches the end of the door's box. The way is open at full width.
- `drops` still lists low steps of up to 1.5 yalm: feet of rocks, roots and wall slopes, and steps inside the chasms. No line was drawn for them.
