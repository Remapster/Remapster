# Review r0, map 263/0 (Yorcia Weald), regeneration ticket

All 38 cells looked at beside the height map, the texture and the game map. No new finding. F001 is fixed. The remark arena-closed is followed: wall-52 and wall-53 close the way at (688,1165) and (673,1180), both end on wall-1, and the arena and the piece between stay at full strength.

## Routes

- Woh Gates to the maze: E-7, F-7, F-8, G-8. Clear.
- Woh Gates to the arena of Yumcax: F-8, G-8, G-9, F-9 (covered way), E-9. The way ends at wall-52, as the remark asks. The picture alone does not say why; nothing on the map names the arena.
- Woh Gates to Cirdas Caverns: G-8, G-7, H-7, H-6, I-6, I-7, J-7, J-8. Clear; the leader crosses the path at J-8/d3 but its dot shows the tunnel.
- North-west arena with the pond: G-6, H-6. Clear.
- North arena and cross-shaped arena: H-6, I-6 and I-7, J-6, K-6. Clear.
- Middle to the round arena: H-8, I-8. Clear.
- Middle to the south arena: H-9, H-10, G-10, G-11, H-11. Clear.
- Cirdas Caverns to the south-east: J-8, J-9, K-9, J-10, K-10, J-11, K-11. Clear.
- H-10 to the south-east: I-10, I-11, J-10, J-11. Clear.

## Unsure

- **The grass banks.** The data counts them as floor players reach; the surveyor left them out as hilltops nobody can reach. The height map supports that, but nobody checked it in the game. If it is wrong, much floor is missing.
- **The leader of Cirdas Caverns** crosses three lines (the tunnel's side and both walls of one path) where the style guide allows fewer (N-11). Paths shut the tunnel in, and the name does not fit inside, so I raised nothing. An editor may prefer another way.
- **The great tree** stands about 45 px west and 65 px north of where the game map draws it. The decorator took the place from the data; I did not check it in 3D.
- **Root gates and thickets** (52 of the 53 doors) are not drawn, as the map has no door symbols. A player may find a path closed that the map shows open.
- **Cirdas Caverns at (1489,976) and (1066,1475)**, two points set by hand in the list of exits, have no label: the first lies on no floor, at the second people only arrive.

## Checks

- lint: OK. reach: OK, the two closed pieces in E-9 are meant. labels: both clear.
- leaders: names Cirdas Caverns, see above. decor-check: names arena-roots on wall-1, meant.
- doors: 12 "wall through" and _7b5 in the open; the pictures show the path open at each. I did not crop each door.
- drops: 167 listed. I followed up the five drops and the longer unseen wall in J-8 of stops.geojson: strips of bank at a drawn wall, or roots and stumps. I did not crop the rest one by one.
