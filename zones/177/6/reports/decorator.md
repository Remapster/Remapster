# Decorator, map 177/6, round r0

No feedback and no findings were open.

## Drawn
- **Stairs in the south** (H-10, I-10): the U that climbs from -16 to about 0 yalm at the passage. 40 lines, about 5 px apart along the middle and fanned at both bends. The real flight has more steps, about 0.25 yalm high and 1 yalm deep each.

## Not drawn, and why
- Water, landmarks, gold buildings, woods: the game map shows none here.
- Labels: the game map prints only its title. There is no exit, and a passage gets no name (E-04). `labels.json` is empty.
- Rock pillars in the three round halls, roots and loose stones: small, and not on the game map (W-08, L-09).

## Unsure
- The surveyor and the cartographer both call the U a smooth ramp. The height map and the 3D view show steps, so I drew stairs (handoff `ramp-is-stairs`). They are rough and hard to see in the texture from above.
- The pillars in the middle of the halls could help a player tell the halls apart. I followed the game map and left them out.
