# Decorator, 253/0, regeneration, round r0

## Remarks and findings

- **ticket-2026-12-31, F007** (H-9): done. The game map's small range is drawn with one mountain stencil, `mountain-centre-2`, at 0.9 of its size and mirrored. Its middle is at (966,1163), 11 px east of the spot named, to keep clear of the closed tunnel end at (914,1168).
- **ticket-2026-12-31, F006** (K-9): the cartographer's. On the preview the tunnel's mouth now reads as open, so the handoff about it is gone.

Nothing else in `decor.svg` changed, and `labels.json` is as it was. The checks of the labels and the decor are clear.

## For the cartographer (in the handoff)

- G-6, (880,720): a ledge line still closes the mouth of the tunnel to H-6. The height map shows floor running through there, with rises of about 1 yalm.

## Unsure

- `mountain-centre-2` has three peaks, as the stencil has; the game map draws two there, a little larger.
- `svgq.py reach` also lists the ridge tunnels at G-9 as cut off. This was not looked into.
- Several mountains stand away from their place on the game map, and the leader of Thousandfall Ridge crosses five lines. Both came from the approved original and are left alone.
