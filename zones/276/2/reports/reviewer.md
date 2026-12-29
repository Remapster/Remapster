# Review r0, map 276/2 (Ra'Kaznar Inner Court)

All 84 cells seen. No findings.

## Checks that said NOT OK, and why they are fine

- Doors: `_7oc` is reported as closed by wall-5. That line is the two sides of the corridor, which is narrower (12 px) than the game's box for the door (19 px). Nothing crosses the way.
- Drops: 89 beside walked floor have no line. The tall ones are the door bars, the scenery round the shaft and the stone gate frames. The rest, up to about 2 yalms, are the small stones and pillars in the halls. The game map draws none of them.
- Reach: the six parts are apart in the data and on the game map.

## What I am unsure of

- **Four closed corridor ends**, D-7, C-10, E-12 and K-10. They are closed as on the game map, and the brief lists no exit or passage there. In 3D (looked at D-7 only) a gate frame stands at the end. The brief has a `map_` marker at each of these four ends and at the six chambers with a dark red plate, so these may be places where players are moved elsewhere. I could not find that in the data I have.
- **The central shaft**, H-8 to I-9, is a thin outline without a fill, as on the game map. This map has no floor or depth there, so I did not judge it as a pit (W-12).
- **Height tones**: the halls at about -80 and -90 yalm look almost like the main floor at -100. The cartographer's three heights span 120 yalms, the least mapgen allows, so I raise nothing. The editors may want to look.
