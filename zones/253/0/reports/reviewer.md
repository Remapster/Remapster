# Review r0 of 253/0, Abyssea - Uleguerand (regeneration ticket #1412)

- The remark `small-hollows-out` is followed: all eight hollows are gone, with no line, fill or hole left.
- New, both low: the tunnel's mouth in K-9 is nearly shut by its own lines (`cartographer`); the game map's small range in H-9 is not drawn (`decorator`).
- F002 (`compose`) is still open: hard tone seams on the flat top of Thousandfall Ridge. It goes to the editors.
- The walls and floors are right at the 20 listed places.

## Routes

The map has no exits, so the routes run between the fields.

- North field (I-5) to the east field (K-7), by J-5, K-5 and K-6: clear.
- North field (I-5) to the high fields (G-6), by H-6: clear. In G-6 a line runs round the end of the gully where the tunnel begins; it is the edge of the upper field, see below.
- East field (K-7) to the south-east field (J-10), by L-8, L-9 and K-9: the mouth in K-9 is very narrow; raised.
- South-east field, from J-10 round the gully to K-11: clear.
- South-east field (I-10) to the south field (G-11), by I-11 and H-11: clear. The old way out in F-12 is closed.
- High fields (G-7) to the field in H-8, by G-8: clear, a dead end closed all round.
- High fields over Thousandfall Ridge, down to the west field (E-8) and the south field (G-10): both drops have their red arrow; the seams of F002 look like edges on the way.

## Checks

- `lint` and `leaders`: only what the approved original has too. `labels` and `decor-check`: clear.
- `doors`: _712 is flagged as narrow; it stands at the closed end of the tunnel in F-9, so nothing is raised.
- `reach`: the mouth in K-9 is raised; the cut-off high fields are explained by the handoff `high-fields`.
- `drops`: 121 beside walked floor without a line. I read the 40 tallest and did not check them one by one; by their places they look like high land and rock behind the cliffs.

## Unsure of

- The mouth in G-6: the `decorator` asks (handoff `gully-mouth-g6`) to open the line round the gully's end at (879,720). I raised nothing: the upper field lies about 18 yalms above the tunnel there, so the line stands on a real drop, and the game map and the original both close it. But it can be read as a closed mouth. An editor may want to decide it, for 5/0 as well.
- Whether players can get into the tunnels of Thousandfall Ridge: that depends on the doors _711 to _717, which the data does not tell. They stay as on the original.
- The frozen waterfall in H-8 (door _718) is drawn closed. I did not look at it in 3D again; an earlier review found rock behind the ice.
