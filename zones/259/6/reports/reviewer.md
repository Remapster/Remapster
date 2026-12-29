# Review r0 of map 259/6

All 37 cells looked at, against the heights, the texture and the game map. No findings.

What the checks flag, and why it is no fault:

- doors: `_772` has no line. It is the east passage, which is open (E-01).
- drops: the 1.0 to 2.1 yalm drops inside the halls are stands, crates and broken racks. The game map draws none of them.
- drops at the gaps of `_p70`, `_p71` and at the two passages: the data has floor there and the game map draws the way through.
- decor-check: the four gate parts lie on the basins' end walls. The gates stand there.

Unsure:

- **Fill of the basins.** The data does not mark the low ground as water, apart from a few scraps. The game map fills it green, so it is drawn as water, in the colour of rivers and not the greener one of ponds. The four openings in the south-west hall have the same fill, not the brown of a pit. I think that is right; an editor may want it otherwise.
- **The great round gates.** The game map draws each as one bar across the way. Here each is two parts with the way open between them, for E-01.
- **Height tone.** The north-east and south-west halls lie about 5 yalm under the walkways and have nearly the same tone. That follows from the set scale (15 yalm to a step), so I raised nothing.
