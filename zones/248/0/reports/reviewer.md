# Review r0, Selbina 248/0

The ticket is done: the four gold houses have their porches. I looked at all 29 cells and raised two findings, both for the decorator.

- **Porches** (remark `house-porches`): followed. Both guild houses, the inn and the Mayor's Residence have the porch at the corners the remark gives, in one shape with the house and with no line between.
- **Ferry** (remark `ships`): followed. The stencil lies at the dock with its live mark, with nothing drawn beside it.
- **Raised, medium:** the teleport to Walk of Echoes inside the Main Gate (H-7) has no name (N-02).
- **Raised, low:** the ledge south-east of the Mayor's Residence (G-9) can be dropped down and has no red arrow (E-09).

## Routes

- Valkurm Dunes to the town: H-6, H-7, stairs in H-8. Clear; the gate fence leaves its opening free. Raised the missing name of Walk of Echoes.
- Town to the Mayor's Residence: G-8, stairs in G-9, F-9. Clear; the porch shows the door. Raised the ledge in G-9.
- Town to the two guild houses: H-8, stairs in G-9 and H-9, I-9. Clear; the porches lie on the outer sides, and the stairs run on under the bridge.
- Town to the Shepherd's Muster: I-8, I-9, stairs in I-9, J-9. Clear; the porch faces the terrace at the top of the stairs.
- Town to the quay: G-9, both stairs in G-10, H-10. Clear.
- Town to the Sea Travel Agency and the ferry: stairs in I-9, I-10, pier in H-10, H-11. Clear.

## What I am unsure of

- **Walk of Echoes.** Its spot is set by hand and not exact, so the name can only stand near it.
- **The ledge in G-9.** The drop comes from a simulated walker, and nobody has tried it in the game. Stairs close by lead back up. The guide lets the arrow go for that only inside a hall, so an editor may not want it here.
- **Mhaura.** The ferry goes there, but the spot in the list lies on no floor or boat, so by E-04 it has no name. An editor may want one at the ferry.
- **The guild roofs.** Players walk on them and over the bridge; the gold hides that, as R-06 says for now.
- **Leaders.** Those of the two guilds cross more lines than N-11 allows. The cliffs lie between name and house, and the game map does the same, so I raised nothing.

## What the checks print, and why it is fine

- `reach`: most closed ways are the porches over doors _6w1, _6w2, _6w3 and _6w0 or the outside stairs of the guilds, all under gold on purpose. The one at 814,1184 is a blind strip behind the Mayor's Residence. The island in I-8 is the closed north wing of the inn.
- `doors`: _6wx and _6wy are gates in a thin rope fence that the game map does not draw.
- `lint`: free ends lie beside stairs, at the gate's opening, where cliffs or the shore fade out, or under the gold. The two gaps are at the bridge, under the gold.
- `drops`: mostly the Sea Travel Agency, the small steps beside stairs and the quay, by their place. I did not open each one in 3D.
- The exit arrow is brown under a red name; E-05 says that waits for compose.
