import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="All three changed remarks are on the map: the sunken road has whole banks on its seven stretches with the rock bridges open, and both crystal ridges are chains with their walls hidden under them. The rest follows the data and the game map, and every exit can be reached. One blemish is left: faint shadows on the high ground beside some ends of the road banks."
d['remarks']={k:"followed" for k in ("cartographer:road-banks-whole","cartographer:crystal-chain-walls","decorator:crystal-ridges-as-chains")}
d['new']=[{"role":"compose","cell":"G-6/d3","box":[922,775,944,806],"ids":["ledge-39"],"severity":"low","category":"correctness",
"title":"Faint shadows lie on the high ground beside the ends of the road banks",
"text":"The drop shadow of the road banks shows as small dark patches outside the banks, near where a stretch ends or parts at a rock bridge. The clearest are at (538, 1180) beside ledge-44, (934, 793) beside ledge-39 and (1016, 952) beside ledge-50. There the outside is the high side: at y 793 the ground west of ledge-39 is at 23 yalms and the road at 13; at y 1174 the ground east of ledge-44 is at 0 and the road at -9; at x 1016 the ground south of ledge-50 is at 7 and the road at -3. The drop shadow in map.svg has a strength of 78 to 103 of 255 at these three spots, so the patches come from it and not from the height tone. A shadow belongs on the low ground only (H-06). Right: the shadow stays between the two banks, on the road, up to their ends. Weaker ones: (643, 1030) beside ledge-43 and (674, 742) beside ledge-32. Also in: D-9, E-6, E-8, H-7."}]
d['changes']=[]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of map 119/0, Meriphataud Mountains (regeneration ticket #211)

All 75 cells were looked at. The three changed remarks are followed and nothing of them got lost. There is one new finding, low, for compose: faint shadows on the high ground beside some ends of the road banks.

## Routes

- Sauromugue Champaign to the Outpost: D-4, D-5, E-5. Clear; the leader crosses the outer wall as on the game map.
- Outpost to Drogaroga's Spine along the road: E-5, E-6, F-6, F-5, G-5, G-6, G-7, F-7. Banks whole, ends and rock bridges open.
- Under the Spine and on to Tahrongi Canyon: F-7, F-8, E-8, D-8, D-9, D-10, E-10, F-10, F-11, F-12. The road goes on at both sides of the chain, so the way under it can be read.
- Fork at G-7 to the Castle Oztroja exit: G-7, H-7, H-8, I-8, I-7, J-7, J-8, K-8, L-8. The road ends in the open at J-8, as on the game map; people walk round the east end of the chain or stay north of it.
- Castle Oztroja to The Sanctuary of Zi'Tah: L-8, K-8, K-7, K-6, J-6, J-5, K-5, K-4, L-4. Clear, both ways round the rock islands open.
- Road to Galesmouth and its canyon steps, then to the field in the south-east: F-8, G-8, G-9, H-9, I-9, J-9, J-10, K-10, K-11. The steps end where people walk round them. The darker middle of the last field is a hollow about 16 yalms deep with gentle sides, so it has no line.
- The south-west field behind the short ridge: E-6, D-6, D-7. The way leads round the south end of the chain.

## Unsure

- **Under the Spine away from the road** the chain looks like a barrier along its whole length, though people can walk under much of it from x 671 to 1226. The remark and L-06 want it so; only the road shows a way.
- **The label Drogaroga's Spine has no leader.** The remark crystal-ridges-as-chains speaks of one, but the map had none before and the game map has none. I took the decorator's reason as good (N-08, N-10).
- **The ids of the chain walls** are wall-301 to wall-304 and not chain-wall-1 and so on, as mg refuses those. The lines are where the remark wants them.
- **Drops into the sunken road and down the canyon steps** have no red arrow. For the drops it lists, the data marks a way back up. Nobody tried it in the game for this review.
- **The top of the Spine** counts as floor in the data (x 1116 to 1440). The map shows no way up, as the game map does. Not checked in the game.
- **The cause of the shadows** in the new finding was not looked for in compose.

## Checks that say NOT OK, and why that is fine

- lint, 56 loose ends: the ends of the road banks, the canyon steps, the free ends of the two ridges and the ledges under the chain.
- drops, 15 without a line: steps at the open rock bridges, spots beside the ridges that the chain covers, and drops of 1 to 2 yalms.
- decor-check, 23: the road lies on its own banks, which the decorator's handoff road-width explains, and the Outpost house on its own outline.
- leaders: the Outpost's leader crosses the outer wall and the road, which has no outline.
""")
