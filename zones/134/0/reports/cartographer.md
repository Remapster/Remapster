# Dynamis - Beaucedine, 134/0, round r1

Done for the ticket (#350): nothing is drawn behind a closed way any more (E-11). All other lines are as they were.

| rows | place | what was done |
|---|---|---|
| 2, 4, 7 | way to Ranguemont Pass | Floor and lines behind the rocks taken out. The wall closes the way at x 694 to 698, along the end of the walkable floor. |
| 1, 6, 12 | way to Batallia Downs | Floor and lines behind the trunk taken out. The wall closes the way at y 1417 to 1421, along the end of the walkable floor. |
| 5, 9 | way to Xarcabard | Floor and lines behind the rockfall taken out. The wall at x 819 to 822 stays. |
| 3, 16 | gate of Fei'Yin | The hall behind the fallen grating taken out. The wall at y 586 stays. |
| 8, 10, 11, 13, 14, 15 | six towers | The covered way now ends at the grille, 2 px earlier than before, with a solid built wall across the end. |

## Findings

- F001: fixed. The hall is gone, and with it the two sides that were to be dashed.
- F002: fixed. The line at the grille is a solid built wall in all six towers; it was dashed and looked open.

## Unsure

- The snow round the back of the Fei'Yin gate building stays, with pale lines. The original draws it that way too, as land nobody reaches, so F-03 fits better than E-11. It does lie behind the closed gate: the reviewer decides.
- With the hall gone, that snow runs on under the gate building, where the hall was.

## Checks

- lint names only the 14 loose ends the approved original has too. reach names only the snow behind the gate.
- drops still lists places with no drawn line. They were left alone, as only the closings were to change.
- The type and line breaks of the label "Sea of Shumeyo" are the decorator's.
