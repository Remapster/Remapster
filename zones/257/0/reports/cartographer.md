# Eastern Adoulin, 257/0, round r0

First drawing; there were no remarks and no findings.

## What I drew
- Streets, arcades, gardens and lawns as built floor, from the ferry landing to the residential exit, with the ramp and the esplanade.
- The town's outer edge, the quay with the way to Rala Waterways, the bridge to Western Adoulin and the two coalition halls.
- The two aqueducts as bridges, with the street's walls dashed below.
- The heights for the shading: main floor 0, highest 45, so the esplanade (40) is clearly lighter than the west town (0).

## On purpose
- **house-blocks**: the ground under the houses is not filled, although the brief asks for it. See the handoff.
- Arcades are open: the wall is at their back. The game map draws it at the front.
- The divider of the ramp runs down to the esplanade's south wall, further than on the game map, because there is a drop of 40 yalms.
- The ramp's west wall is moved 5 px onto the aqueduct's edge, so that there is one line and not two.
- The town edge beside the ferry landing (x 864 to 928) and at the south (x 864 to 992) follows the game map. The data has bare rock or water under the houses there.
- The shore lines are only as long as on the game map. In the north the line is the game map's: the data there is flat rock at water height.

## Unsure
- Whether the house blocks should be filled.
- The road to the castle is drawn along the parapets in the data, with its north side at y 620 to 668. The game map turns it east further south, at about y 812.
- At x 1811 the road changes from near white to the tone of context in one step.
- The opening for the way to Rala Waterways could be read as a gap in the street's parapet.

## Checks
- `reach` reports three islands. Two are the parts behind the west aqueduct, which people reach by walking under it; the third is the castle aqueduct, which nobody reaches.
- `lint` lists free ends of the shores, ledges and ramp divider, and the mouth at the quay. All are meant.
- `drops` still lists plant pots, planters, a cart and furniture, which get no line.

# Round r1

- **F003**: partly. The road to the castle has floor and walls along its whole course and fades at the end. A step of tone is left at x 1811.
- **F004**: fixed. The aqueducts' walls keep clear of the two round domes.
- **F005**: fixed. Both open ends fade out.
- **F006**: fixed. The library's wall is an arc on its circle.

The change in brief.md only repeats my own handoff and asked for nothing.

# Round r2

- **F008**: fixed. The way from the ramp into the round bay is open: the aqueduct's wall has a gap there, and the ledge starts further south, at y 1049.

The change in brief.md asked for nothing.
