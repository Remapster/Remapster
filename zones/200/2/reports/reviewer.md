# Review r0 of map 200/2, Garlaige Citadel

The map has what the remark corner-chambers-one-wall asks for: one wall line at y 958 and one at y 1026 behind the four small corner chambers, with every doorway open. No new finding. F001 (low, for compose) is still open.

## Routes

- Sauromugue Champaign to the north gate and the eight chambers: I-5, I-6, H-6, G-6. Clear. The hole at (862,800) fills the corridor; the way round is through the side chambers.
- Sauromugue Champaign down the side way to the caverns: I-5, I-6, I-7, H-7. One way only, by the broken stairs at (1133,864); the arrow says so.
- North hall by the caverns to the south hall: H-6, H-7, I-7, I-8, I-9, H-9. Clear.
- Caves to the middle chambers and on to map 200/1: H-9, H-8, G-8, F-8. Clear. In the middle corridor two holes lie at doorways; the other doorways lead round them.
- South hall to map 200/3 by the gate: H-9, H-10. Clear.
- Map 200/3 by the broken stairs to the south hall and the south-west crossing: G-10, G-9, F-9. One way only at (864,1235); the arrow says so.

## Unsure

- **One-way arrows at 0.3 of their size** (I-7, G-10). This is the smallest size L-06 allows. The heads keep a little over 1 px to the walls, where E-09 asks for about 2. They read well at zoom 2 but are tiny on the whole map. I raised nothing, as the corridors have only about 9 px of free floor.
- **Holes at doorways** (G-8). The holes at (926,976) and (928,1005) lie right at two doorways, which look nearly closed by the holes' lines. The last run's 3D view showed the same, so I left it.
- **Four holes in the south-west** (F-9). Little floor is left between them, in the data as on the map. The way leads to a dead end.
- **Corridors the game map does not have** (H-6, I-5, I-6, I-7). They are real floor and lead to the only exit, so they belong on the map.

## Tools

`lint` and `doors` report six spots, all fine: the doors _5kn, _5ko, _5ke and _5kf hang 6 yalm over open gates, and the gap at (852,806) and the loose end at (922,1012) are sides of doorways. `reach`, `drops`, `labels`, `leaders` and `decor-check` report nothing.
