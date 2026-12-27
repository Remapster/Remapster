# Review r0 after the zone review, map 178/3 (The Shrine of Ru'Avitau)

All 5 cells looked at. F002 is fixed, F003 is withdrawn. No new finding, none open.

## For the zone review and the editors

- **Warp platforms (F003).** The way up is a flight of steps, not a ramp. The 3D views at two of the four platforms show treads and risers. The height map alone does not prove it: with steps about 1 px deep, a smooth slope would read much the same there. So the stair lines stay here. If the other maps of the zone have the same model, they need the stair lines too for Z-01. I see only this map, so I could not check them.

## Unsure

- **Water in the side channels.** The brief's table says the game map shows no water there. The data marks it as water and the game map fills it with a grey that no hall has, so it stays water, now in the pond colour.
- **Width of the gates.** The eight gates are 22 px wide, and the corridor is drawn 30 px wide with no narrower spot at them. R-06 (Dungeon) asks for the true width of a doorway; W-07 lets a jog under 1.5 yalms go, and this one is about 1.2 yalms a side. I followed W-07 and raised nothing.

## What the checks flag, and why it is fine

- `lint`, 8 loose ends: the feet of the four warp stairs, open on purpose.
- `doors`, 16 with no line: eight are the gates, open across the corridor; eight are standing stones, no openings.
- `reach`, 2 places: the north and south halves do not join on the game map either.
