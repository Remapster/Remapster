# Surveyor's report, 134/0 Dynamis - Beaucedine, r0

## Trims

`trim.json` is unchanged.

- `glacier`: the open ground. Everything more than 3 yalms over the floor is cut: trees, tower roofs, the gate of Fei'Yin.
- `tower-stairs`: the stairs in the six towers, which lie partly under the ground.

The cover passes: 99.6 % of `glacier`, 99.8 % of `tower-stairs`, 99.7 % of all walkable floor. "Floor no picture shows" lists 29 places, all of them unreachable and open to the sky; by their heights they are plateaus and hilltops. I did not look at each one in 3D. I looked at both trims and their wall lines.

## The ticket

- **Closed ways (E-11).** I measured where the walkable floor ends at each closing; the cartographer closes the wall there. The values are in `handoff.json`.

| way | the floor ends at (px) | leave out |
|---|---|---|
| Ranguemont Pass | x 694 | x 652 to 694 |
| Batallia Downs | y 1421 | y 1421 to 1459 |
| Xarcabard | x 819 | x 703 to 819 |
| Fei'Yin | y 583 | the hall, y 512 to 583 |
| six tower stairs | the iron grille in each | about 16 px of stairs past it |

- The trims still show the land behind the closings. A trim removes only what hides floor, and a changed trim would move the ground under every later role.
- **Sea of Shumeyo.** This is a label, for the decorator. Nothing changes in the trims.
- F001 is the cartographer's. It falls away once the hall behind the gate is left out.

## Unsure

- The snow round the back of the Fei'Yin gate building: the earlier handoff says nobody could reach it in the original either. I read that as F-03 (pale lines), not E-11. The reviewer decides.
- The fallen trunk at the Batallia way looks like an open arch in 3D. The walkable floor stops there, and the exit is gone, so I take it as closed.
