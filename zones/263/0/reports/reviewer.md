# Review r0, map 263/0 (Yorcia Weald), regeneration ticket of 2026-12-31

All 38 cells looked at, the two northern edge pictures without the height map, the rest beside the height map, the texture and the game map. One new finding, low, for the editors (`data`): nothing shows how people get into the closed arena of Yumcax. Nothing for a role to fix.

The ticket: H-11 has no name at (1065,1469). The remark teleport-name says people only arrive there, and N-02 gives places of arrival none. So the map is right as it is, and the decorator's handoff says so.

## Routes

- Woh Gates to the maze: E-7, F-7, F-8, G-8. Clear.
- Woh Gates to the arena of Yumcax: F-8, G-8, G-9, F-9 (covered way), E-9. The way ends at wall-52, as arena-closed asks. The picture does not say why, nor how people get in: raised.
- Woh Gates to Cirdas Caverns: G-8, G-7, H-7, H-6, I-6, I-7, J-7, J-8. Clear; the leader crosses the path at J-8/d3, but its dot shows the tunnel.
- North-west arena with the pond: G-6, H-6. Clear.
- North arena and cross-shaped arena: H-6, I-6 and I-7, J-6, K-6. Clear.
- Middle to the round arena: H-8, I-8. Clear.
- Middle to the south arena: H-9, H-10, G-10, G-11, H-11. Clear.
- Cirdas Caverns to the south-east: J-8, J-9, K-9, J-10, K-10, J-11, K-11. Clear.
- H-10 to the south-east: I-10, I-11, J-10, J-11. Clear.

## Unsure

- **The place of the teleport.** The ticket and the remark say (1065,1469), H-11. The data and the brief here have the marker at (1152,1388), I-11, set by hand and marked as arrival only. I take the two for the same teleport, as the decorator does. Neither spot has a name, so the map is the same either way; the marker's place may need a look.
- **Arrival only** rests on the editors' word in teleport-name and the mark in the brief; nothing in my data shows it by itself.
- **The jump into the arena.** E-13 and E-14 are newer than the last review. That the arena counts as a battlefield is my reading of arena-closed.
- **The grass banks.** The data counts them as floor; the surveyor left them out as hilltops nobody can reach. The height map supports that, but nobody checked it in the game.
- **The leader of Cirdas Caverns** crosses three lines, where N-11 allows fewer. Paths shut the tunnel in, so I raised nothing. I did not measure other ways out.
- **The great tree** stands north-west of where the game map draws it. The decorator took the place from the data; I did not check it in 3D.
- **Root gates and thickets** are not drawn, as doors have no symbols. A player may find a path closed that the map shows open.
- **Cirdas Caverns at (1489,976)**, a point set by hand, lies on no floor and has no label.

## Checks

- lint: OK. reach: OK, the two closed pieces in E-9 are meant. labels: both clear.
- leaders: names Cirdas Caverns, see above. decor-check: names arena-roots on wall-1, meant.
- doors: 12 "wall through" and _7b5 in the open. The path is open at each in the cell pictures; I did not crop each door.
- drops: 161 beside walked floor without a line. I did not follow them up one by one; in the cells they fit the foot of the banks and the roots named in the handoff roots-left-out.
- stops.geojson: 16 unseen walls and no drop. Two are longer than a yalm: one at the pond in G-6, one at the north-west corner of the arena in J-8, which I cropped at zoom 8: the path beside it is open.
