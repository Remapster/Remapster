# Review r0 of 253/0, Abyssea - Uleguerand (regeneration ticket #1719)

- Both changes of the ticket are there. F006: the tunnel's mouth in K-9 is 7 px wide and reads as open. F007: the small range stands in H-9, 11 px east of the spot named, to keep clear of the closed tunnel end.
- Nothing new is raised.
- F002 (`compose`) stays open, but is now only a blemish: most of the tone seams on Thousandfall Ridge are gone, and one narrow darker strip is left at about x=756, from y=1050 to y=1120. It goes to the editors.
- The eight small hollows of the remark `small-hollows-out` are still gone.

## Routes

The map has no exits, so the routes run between the fields.

- North field (I-5) to the east field (K-7), by J-5, K-5 and K-6: clear.
- North field (I-5) to the high fields (G-6), by H-6: clear. In G-6 a line runs round the end of the gully where the tunnel begins; see below.
- East field (K-7) to the south-east field (J-10), by L-8, L-9 and K-9: clear now; the mouth in K-9 is open.
- South-east field, from J-10 round the gully to K-11: clear.
- South-east field (I-10) to the south field (G-11), by I-11 and H-11: clear. The old way out in F-12 is closed.
- High fields (G-7) to the field in H-8, by G-8: clear, a dead end closed all round.
- High fields over Thousandfall Ridge, down to the west field (E-8) and the south field (G-10): both drops have their red arrow.

## Checks

- `lint`, `leaders`: only what the approved original has too. `labels`, `decor-check`: clear.
- `reach`: only the cut-off high fields, which the handoff `high-fields` explains.
- `doors`: _712 is flagged as narrow; it stands at the closed end of the tunnel in F-9, so nothing is raised.
- `drops`: 121 beside walked floor without a line. I read the 40 tallest in the list and did not check them one by one; by their places they look like high land and rock behind the cliffs.

## Unsure of

- The mouth in G-6: the `decorator` still asks (handoff `gully-mouth-g6`) to open the line round the gully's end at (879,720). I raised nothing, as the last review did: the line is the edge of the upper field, about 18 yalms above the tunnel by that review's measure, and the original closes it too. But it can be read as a closed mouth. An editor may want to decide it, for 5/0 as well.
- Whether players can get into the tunnels of Thousandfall Ridge: that depends on the doors _711 to _717, which the data does not tell. They stay as on the original.
- The mouth in K-9 is drawn wider than the true floor, which is about 4 px at its neck. That is what the ticket asks for.
- The frozen waterfall in H-8 (door _718) is drawn closed. I did not look at it in 3D again; an earlier review found rock behind the ice.
