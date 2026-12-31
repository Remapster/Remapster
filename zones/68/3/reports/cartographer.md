# Cartographer, map 68/3, round r0 (regeneration)

No open findings. Two remarks, both done. The rest of the drawing is as the last run left it.

## Remarks

- **exit-roads-shorter**, done. All four ways run straight on past the exit and end open: G-6 at x 922, G-8 at x 942, J-8 at x 1238, Halvung at y 806. The floor and walls behind are gone, also where the data has floor. I compared each with the game map, and they end about where its roads fade. This replaces the bend asked for in F001.
- **bank-upper-step**, done. The upper step of both banks is a ledge (ledge-7, ledge-8) along the points given. The heights show a fall of about 2 yalms there. One point differs: the south one starts at (912,1314), not (912,1313), so that it sits on the wall. The lower ledges are unchanged.

## Chosen by me

- On three of the exit roads the piece that fades starts 9 to 15 px before the exit. When it started at the exit, it was too short and compose drew no sides on it.

## Checked, nothing changed

- stops.geojson: every drop in it already has its ledge, and its one unseen wall runs along the pond's edge.
- Out of reach: the low banks at the wall of three chambers, (870,985), (1062,1050), (1370,987). No line, by W-05: about 2 yalms high in all, and either narrow or split in two low steps. The game map draws none.
- svgq finish: exits and passages are fine. It lists five loose ends, which are the open ends of ledges, and drops at trunks, roots and a hollow of the great chamber, left out on purpose as before.

## Unsure

- The three banks at the chamber walls are close to the limit of W-05. If other maps of the zone draw the same banks, these should follow (Z-01); I cannot see those maps from here.
- The end chamber in the south-east (1066,1308) is still drawn as a pond; the surveyor calls it a pit.
- That the four full-width ledges work one way only comes from a simulated walker, not from the game.
- The ways past the passages at (1055,736), (960,672) and (1408,1056) are still approximate; the remark names only the exits.
- The preview shows a pale patch in the north round chamber, round (962,882). It comes from the shading, not from the drawing, perhaps because the height map has no values in that chamber (none at six points measured); the cause is not proved. Handed on to the surveyor.
