# Surveyor's report, 178/1 The Shrine of Ru'Avitau, r0

**The cover does not pass, and no trim can make it pass as the game's data stands.** Eight oval rooms have a floor that people cross but the game does not draw. They are about 680 m.u.2, 6% of the floor. With their ceilings gone, nothing is left to show. I left them in the count, because they are real floor. By my own sum, without them the halls trim would be at 98.4% and the whole floor at about 98.0%.

| trim | visible | hidden | nothing drawn |
|---|---|---|---|
| halls | 92.2% | 1.5% | 6.3% |
| spiral-middle | 99.7% | 0.3% | 0.0% |
| spiral-bottom | 99.5% | 0.3% | 0.3% |

All floor: 92.0% shows in a trim.

## Trims

- **halls**: every hall and corridor, the two ramps, and the landing and first quarter of the central spiral. Everything more than 3 yalms over the floor is cut: the whole map lies under closed ceilings. A lower cut (2 yalms) showed a little more floor but tore teeth into the edges of the entrance halls.
- **spiral-middle** and **spiral-bottom**: the two turns of the spiral under the first. The last one ends at the passage to map 178/15.

## Marked as not floor

- The bottoms of six pits. People walk over them at height -0.1, on a floor the game does not draw.
- Wall faces, wall ledges, door frames, pillar feet and fountain tops over 2.4 yalms. Real floor ends at 2.1, except on the two ramps, which are left out of this. The entrance halls' ledges, at about 10 yalms, are the tops of bulging walls; the data calls them reached, but I saw no way up.

## Remarks and findings

None this round.

## Unsure

- Whether the program should leave the eight oval rooms out of the cover, as it does floor that has nothing drawn over it at all. They count only because they have a ceiling.
- The wall lines have gaps along the oval rooms, the entrance halls and the spiral. The cartographer needs the floor outline there. I tried no other tracing values.
- The marks for wall faces cover large boxes. I checked them by the cover picture and by points in the exits and halls, not wall by wall.

## Round r1

The trims are the same as in r0, on purpose. The cover failed again for the reason above, and I looked for a way round it:

- A trim can only cut, drop or keep what the game has, or mark something as scenery or not floor. Nothing fills in undrawn floor.
- Leaving the eight oval rooms out of the target (`exclude`), tried in scratch only, brings the halls trim to 98.5%. The whole floor still fails: that count takes in every reached floor, targeted or not.
- Marking the eight rooms as `scenery` or `notfloor` would take them out of the count. I did not do it: they are real floor, on the only drawn way from four of the exits, and the role guide keeps these marks for what is no floor.

What is needed is a decision outside the trims: accept this cover for 178/1, or let the cover leave out floor that has only a ceiling over it and nothing drawn at or under it. An editor or the coordinator can also tell me to mark the rooms all the same.

## Round r2

Nothing changed: no new input, and no decision on the eight oval rooms. The trims stay as they are. Tried in scratch only: marking the eight rooms as `scenery` makes the cover pass (halls 98.5%, all floor 98.0%). It is not in `out/trim.json`: the rooms are real floor, and only an editor or the coordinator should decide to mark them otherwise. The trim with the marks is `scratch/probe-trim.json`.
