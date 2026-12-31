# Review r0 of 95/0, West Sarutabaruta [S]

Two new findings, both on the names at the Cavernous Maw in H-9, and F001 stays open. The map goes back to the decorator. All 23 spots and the whole map were looked at.

| finding | severity | what |
|---|---|---|
| new | high | `teleport.maw_present_right:95` came from the original: it names this very zone and lies across the name Windurst Waters [S] |
| new | medium | the leader of `teleport.maw_past_right:115`, the right name, runs through the mountains |
| F001 | low | the arrow to Windurst Waters [S] stands 8 px east of its tunnel's end |

## Checks

- Lint, doors and decor-check are clean. Reach shows only the tunnel at G-9, whose closing is meant.
- `svgq labels` lists the overlap at J-10 but still ends with OK. It does not list `teleport.maw_past_right:115`, which is only in `exits.json`, so neither it nor `svgq leaders` tests that leader.
- The drops tool lists 22 without a line that the original lacks. The tallest, 5.7 yalms, is at the fort gate, whose towers are drawn. The others are 2.3 yalms or less; I did not go through them one by one.

## The four red arrows

They stand where they stood. This review did not measure them again; the last one found drops of 6.3 to 8.3 yalms at them.

## Routes

- Fort Karugo-Narugo [S] to Windurst Waters [S], by I-4, I-5, H-6, H-7, H-8, I-8, J-8: open and clear; the arrow at J-9 is F001, the name at J-10 is raised.
- Field to the closed way at F-7, by H-6, G-6, F-6: ends at a wall, the Yagudo tower helps to explain it.
- Field to the closed ways at J-4 and K-7: both end at a straight wall with a tower beside it.
- F-6 to the Northwest tower, by F-5, G-5, F-4: the ledge and its arrow read well.
- H-8 to the Cavernous Maw at H-9, by I-8, I-9: the way is clear, its two names are raised.
- H-8 to the Southwest tower and the nook at I-10, by I-9, H-10, H-11, G-11: clear.
- G-8 to G-9 over the ledge: arrow clear, the new leader crosses the hills beside it (raised); the tunnel at G-9 reads as shut.

## What I am unsure of

- **Place of the Maw's name**: the original's place in the east is partly taken here by the name Windurst Waters [S]. One of the two may have to move.
- **Tunnel at G-9**: nobody is known to get in, so E-11 would leave it out. It stays because the remark balga-tunnel-ledge says so.
- **Mouth of the way to the fort**, about (1095, 602): the opening looks narrower than it is. It follows the walkable floor, so I left it.
- **Craters and low barricades** are not drawn: small, walked through or past, and not on the game map (W-08).
