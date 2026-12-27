# Review r0, map 178/3 (The Shrine of Ru'Avitau)

All 41 cells looked at. One finding, medium, for the cartographer: the four side channels lack the narrow middle that the game map and the data show. The decorator's handoff `channel-waist` says the same, and I agree with it.

## Unsure

- **Water in the side channels.** The brief's table says the game map shows no water there. The data marks it as water and the game map fills it with a grey that no hall has, so I left it as water. An editor who knows the place may see it otherwise.
- **Width of the gates.** The eight gates are 22 px wide, and the corridor is drawn 30 px wide with no narrower spot at them. R-06 (Dungeon) asks for the true width of a doorway; W-07 lets a jog under 1.5 yalms go, and this one is about 1.2 yalms a side. I followed W-07 and the cartographer's handoff `smooth-walls`, and raised nothing.

## What the checks flag, and why it is fine

- `lint`, 8 loose ends: the feet of the four warp stairs, open on purpose.
- `doors`, 16 with no line: eight are the gates, open across the corridor; eight are standing stones, no openings.
- `reach`, 2 places: the north and south halves do not join on the game map either.
