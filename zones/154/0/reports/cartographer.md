# Dragon's Aery, 154/0: cartographer, round r0

This run is for a regeneration ticket. There was one remark, neck-steps, and no findings. I drew the two ledges it asks for. The rest of the drawing is as it was.

## The remark
- **neck-steps:** done, through the points it gives.
  - I-8: `ledge-2`, from wall-te0278 at (1165, 997) by (1165, 1010) to wall-taba06 at (1165, 1017). The height map shows the bank there: -6.0 above, -7.8 below.
  - J-7: `ledge-3`, from wall-te0278 at (1253, 907) by (1266, 910) to wall-taba06 at (1272, 908). The height map shows -6.7 above and -7.7 just below, then has a gap in the tunnel.

## What follows from it
- Both ways go down only: from the west tunnel east into the round chamber, and from the chamber north into the northeast tunnel. So the cave can be walked one way, from the south exit to the exit to The Sanctuary of Zi'Tah.
- Each ledge needs a red one-way arrow (E-09). The handoff tells the decorator where and which way.
- `svgq.py reach` finds that exit and the round chamber cut off. That is meant, and the handoff says so.
- The surveyor's remarks tunnel-mouth and west-bank take both mouths as open, with no ledge. The editor's remark goes before them.

## Checks
- I looked at the preview of the whole map, and of the round chamber and the pond chamber up close.
- `svgq.py finish`: lint, reach and doors are OK. Drops is NOT OK for two rises of 1.1 and 1.2 yalms in the pond chamber, each about 2 yalms long or less. I drew no line at them.

## Unsure
- **Shadow at J-7:** compose shades the lower side of ledge-3 only faintly, about a third as strong as at I-8, as the height map has a gap there. I cannot change that in the drawing.
- **Shelves in the pond chamber:** the last handoff gave the east one, near (936, 896), as 1.1 to 1.5 yalms high. I measured about 2, and corrected the text. By W-05 it could have a ledge. I left it as it was, since nobody asked for one and the game map draws none.
- **South hook, near (916, 1078):** still drawn because the game map has it. The data has no walkable floor there.
- **Solid walls past the exits:** still set with `data-covered="no"`, though compose would dash them.
