# Review r1 of map 119/0, Meriphataud Mountains (regeneration ticket #921)

r0 looked at all 75 cells and found both changed remarks followed. r1 looked at the 8 cells round the one change: the doubled name Meriphataud Mountains [S] is gone and F005 is fixed. Nothing new was found. F004, the faint shadows on the high ground beside some ends of the road banks, stays open for compose, low.

## Routes

- Sauromugue Champaign to the Outpost: D-4, D-5, E-5. Clear; the leader crosses the outer wall as on the game map.
- Outpost to Drogaroga's Spine along the road: E-5, E-6, F-6, F-5, G-5, G-6, G-7, F-7. Banks whole, their ends open. The two rock bridges read as bridges: solid edges, the road's sides faint under them, and people cross from north to south.
- Under the Spine and on to Tahrongi Canyon: F-7, F-8, E-8, D-8, D-9, D-10, E-10, F-10, F-11, F-12. The road goes on at both sides of the chain, so the way under it can be read. It runs on under the rock bridge at E-10 too.
- Fork at G-7 to the Castle Oztroja exit: G-7, H-7, H-8, I-8, I-7 (rock bridge), J-7, J-8, K-8, L-8. The road ends in the open at J-8, as on the game map; people walk round the east end of the chain or stay north of it.
- Castle Oztroja to The Sanctuary of Zi'Tah: L-8, K-8, K-7, K-6, J-6, J-5, K-5, K-4, L-4. Ways clear, both ways round the rock islands open. The name beside the Maw at K-6 stood twice in r0 (F005) and now stands once; walked again in r1.
- Road to Galesmouth and its canyon steps, then to the field in the south-east: F-8, G-8, G-9, H-9, I-9, J-9, J-10, K-10, K-11. The steps end where people walk round them. The darker middle of the last field is a hollow about 16 yalms deep with gentle sides, so it has no line.
- The south-west field behind the short ridge: E-6, D-6, D-7. The way leads round the south end of the chain.

## Unsure

- **Under the Spine away from the road** the chain looks like a barrier along its whole length, though people can walk under much of it from x 671 to 1226. The remark and L-06 want it so; only the road shows a way.
- **The label Drogaroga's Spine has no leader.** The remark crystal-ridges-as-chains speaks of one, but the map had none before and the game map has none. I took the decorator's reason as good (N-08, N-10).
- **The ids of the chain walls** are wall-301 to wall-304 and not chain-wall-1 and so on, as mg refuses those. The lines are where the remark wants them.
- **Drops into the sunken road and down the canyon steps** have no red arrow. For the drops it lists, the data marks a way back up. Nobody tried it in the game for this review.
- **The top of the Spine** counts as floor in the data (x 1116 to 1440). The map shows no way up, as the game map does. Not checked in the game.
- **The cause of the shadows** of F004 was not looked for in compose.
- **The place of the Cavernous Maw** is set by hand and not exact, so its name may stand a little off. The map draws no sign for the Maw itself.

## Checks that say NOT OK, and why that is fine

- lint, 40 loose ends: the ends of the road banks, the canyon steps, the free ends of the two ridges and the ledges under the chain.
- drops, 13 without a line: spots at the edges of the rock bridges, spots beside the ridges that the chain covers, and drops of 1 to 2 yalms.
- decor-check, 29: the road lies on its own banks and on the edges of the rock bridges, which the decorator's handoff road-width explains, and the Outpost house on its own outline.
- leaders: the Outpost's leader crosses the outer wall and the road, which has no outline.
- reach, 2 islands, both meant: the sunken road between the first two rock bridges, which runs on under them, and the Outpost house.
- labels says OK for its 7. It does not check the names mg adds from exits.json, so the name beside the Maw was checked by eye.
