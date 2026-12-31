# Review r0, 260/0 Yahse Hunting Grounds

All 49 cells looked at. No new finding. F001 is fixed (canopy.5 stands clear of wall-20), F002 is accepted (the remark islet-line-full keeps the islet's full line).

What this run was for is on the map:

- **Woods:** all eleven woods and the five single trees are of tree-adoulin; the palms at the beaches stayed. No tree lies on a path, wall or arrow.
- **Banner:** the banner of Adoulin stands in the west at full size, its words between two grid lines, clear of the trees and names. It is the free place nearest to the exit to Eastern Adoulin that `svgq.py banner` finds, though about 1100 px away from it.
- **Eastern Adoulin:** the arrow starts on the water past the south beach and the name follows on the open sea, as the remark exit-eastern-adoulin gives it.

## Routes

- Moh Gates (north) to Ceizak Battlegrounds (west): H-5, H-6, H-7, G-7, F-7, F-8, G-8, G-9, F-9, F-10, F-11. Open all the way.
- Moh Gates (west) to Ceizak Battlegrounds (middle): E-9, F-9, G-9, H-9, H-10, H-11. Open all the way.
- Moh Gates (north) to the north beach: H-6, H-7, I-7, I-6, I-7, J-7, K-7. Open; the north-east ring path (J-5, K-5, K-6) joins it.
- Middle beach to Moh Gates (west): K-8, J-8, I-8, H-8, H-9, G-9, F-9. Open; the shore ends the beach.
- South beach and the boat to Eastern Adoulin to Ceizak Battlegrounds (east): K-9, J-9, J-10, J-11. Open; the arrow on the water shows that the way goes on by boat.
- Dead ends in E-6, G-6, I-5, F-8, G-8, F-9, I-9, G-10 and J-9: each is closed by its wall, as on the game map.
- Cleared up: the unseen walls of stops.geojson all lie within about 4 px of the drawn shore lines, so none crosses a way. The rock band that the texture shows across the middle and south beach is no step: the measured floor runs on without a break from about 0 to -4 yalms, so no line is missing there.

## What I am unsure of

- **The islet.** Nobody has tried whether players can land there. If they can, an editor has to say whether it gets floor.
- **The grass above the paths.** The data counts it as floor, but calls large parts of it out of reach. The game map draws only paths and clearings, so I agree with leaving the grass out. Nobody has tried it in the game.
- **Markers on the bank.** A few gathering points and waypoint_3 stand up to about 7 px outside the walls. I take them as used from the path, as the cartographer does. This is not proven.
- **The Frontier Station.** The remark exit-eastern-adoulin names it, and the marker waypoint_fs stands on the south beach (K-9). The data gives that place no name and marks no outpost, so I ask for no label (N-02). An editor may want one.
- **Three names "Ceizak Battlegrounds".** The exits are more than 160 px apart, so each has its own name (E-05), where the game map prints one for all three.

## Lines the tools print that are no fault

- lint: the two loose ends are the ends of the coast, which fades out as on the game map.
- doors: the six with "no line" are colonization reives in open ways and the door _78a on the south beach by waypoint_fs. The way stays open at each.
- drops: they lie on the grass above the paths or at the cave mouths.
- labels: Eastern Adoulin lies over water because the remark places it there.
