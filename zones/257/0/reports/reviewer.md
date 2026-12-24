# Review r1, Eastern Adoulin (257/0)

All five findings for the cartographer and the decorator are fixed: the castle gate, the faint castle road, the lawns, the loose house line and the two names (F010, F011, F013, F015, F016).

Still open, all low:
- For compose: the ramp's tone steps (F007), the shadow on the aqueduct (F012) and the dark knots where faint lines meet (F014).
- New, for the decorator: the fountain planter's east side lies 1 px beside the lawn's line.

## Unsure

- The gate's middle is an open gateway in the models. The walkable floor stops there over the whole width, so the wall has no opening. I agree with the cartographer on that.
- Coronal Esplanade is two types smaller than a street's name should be. A larger type does not fit west of the gate, so I left it.
- The castle road's stretch along y 620 to 668 is shown in the models only by its south parapet, so its width there is a guess.
- The arrow to Rala Waterways touches the dashed sides of its narrow way, and "Residential Area" is 91 px from its arrow (the style guide says 80). I raised neither.
- Four names stand on the sea, as the town's west side has no land.

## What the tools flagged and why it stays

- reach: three islands. The ramp and esplanade join the town under the western aqueduct; the castle road lies behind the gate; the eastern aqueduct is walked by nobody.
- labels and leaders: the names on the sea are explained above. The leaders end on gold buildings, which cover the rooms.
- lint and drops: as in r0. No new ones; the tall drop at x 1443 now has its line.
