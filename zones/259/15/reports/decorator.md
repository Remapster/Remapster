# Decorator, map 259/15 (Rala Waterways [U]), r1

## Findings
- **F002, fixed.** The low ground beside the walkways is water now, in the colour the finding names, on the water layer. In r0 I had given it a rock tone, because this map's data has no water surface there. The shapes are the same, with new ids: `water.west`, `water.garden`, `water.platform`. They run under the wall lines, so their corners are on whole px again.

## The changed floorplan
The west walkway is now open to map 1. The water stops at the wall on both sides of the way, so nothing else had to change.

## Unchanged
The four planting beds in farm green, the five treads of the east stairs, and no labels: the game map prints no name and the data lists no exit or place.

## Unsure of
Nothing that needs a decision. This map's own data still shows no water surface; the water rests on the finding and the game map.

## Checked
`decor-check` reports nothing. I looked at the preview of the whole drawn area, and close up at the west passage and the south openings.
