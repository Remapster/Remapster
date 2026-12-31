# Decorator, 138/3 Castle Zvahl Baileys [S], r0

This map is an alternate of 161/15. `decor.svg` and `labels.json` are unchanged in this round: what the new remark asks for was in the files already when the round began.

## round-rooms-one-arrow

Each round room has one red arrow, at its highest ledge. None of the other eight still stands, among them the three the brief lists as not carried over (drop-se-nw, drop-se-ne, drop-sw-nw). The twelve ledges are as they were. Heights measured on the height map, in yalm; the floor of all four rooms is at -3.96.

| arrow | at (px) | its ledge | the other two ledges |
|---|---|---|---|
| drop-nw-nw | (885, 821) | 7.96 | south-west 3.93, south-east -0.04 |
| drop-ne-ne | (1099, 821) | 7.96 | south-west 3.93, south-east -0.04 |
| drop-sw-sw | (885, 1163) | 7.96 | north-east 3.93, north-west -0.04 |
| drop-se-se | (1099, 1163) | 7.96 | north-east 3.93, north-west -0.04 |

In the preview each tail lies on the ledge and each head on the floor of the room.

## hall-arrows-from-161

The data of this map bears out all eight arrows of the great hall, so all eight stay. At each one, people can go down and not up. The heights are from the run of 2026-12-30; the drop lines were checked again in this round and still hold.

| arrow | edge at (px) | from | down to | heights (yalm) | `stops.geojson`: drop to, fall | way back up |
|---|---|---|---|---|---|---|
| drop-hall-north-w | (980, 938) | north-west quarter | north arm, going east | 3.97 to -0.04 | SE, 3.7 | none |
| drop-hall-north-e | (1004, 951) | north-east quarter | north arm, going west | 3.97 to -0.04 | SW, 3.7 | none |
| drop-hall-south-w | (980, 1026) | south-west quarter | south arm, going east | 3.97 to -0.04 | E, 3.7 | none |
| drop-hall-south-e | (1004, 1048) | south-east quarter | south arm, going west | 3.97 to -0.04 | W, 3.7 | none |
| drop-hall-east-n | (1026, 980) | north-east quarter | east arm, going south | 3.97 to -0.04 | SW, 3.7 | none |
| drop-hall-east-s | (1046, 1004) | south-east quarter | east arm, going north | 3.97 to -0.04 | N, 3.7 | none |
| drop-hall-west-s | (968, 1004) | south-west quarter | west arm, going north | 3.97 to -0.04 | N, 3.7 | none |
| drop-hall-west-n | (940, 980) | north-west quarter | west arm, going south | 3.97 to -0.04 | SE, 3.7 | none |

- **Heights**: measured across each edge, 16 px to both sides, on the height map. The floor is level on both sides and falls about 4 yalm within some 2 px at the drawn ledge. People climb 1 yalm at most.
- **Direction**: SE and SW are lines that run round the corner of a quarter, along two arms at once. At the arrow itself the lower side is the one the arrow points to.
- **Way back**: "none" is the simulated walker's answer, `way_back: false`, for each of these lines. The height map shows no ramp or steps along the four ledges either.
- **In 3D**: seen along all four arms, the rims are open rock, with no railing and no steps.

## As before

- **The six differences from the original**: one is a set of cages hanging from the ceiling, the others are small stacks of crates and jars. The game map shows none of them, and the floor runs on round them. Nothing is drawn for them.
- **Labels**: none. The game map prints no name but the title, and the brief lists no exits with a label.
- **Water**: the brief lists none, and none is drawn.

## Unsure

- That people can step off these ledges, and find no way back, rests on the height map, the 3D views and the simulated walker. Nobody tried it in the game for this report.
- The crate stacks could be drawn as small boxes if the editors want the [S] map to look different from the original. They are about 8 to 14 px wide.
- The texture shows more small crates in the great hall, such as at (1032, 920), (1012, 960) and (1034, 1014), and in the north-east hall at (1226, 763). The table of differences does not list them, and I cannot tell whether they are new. They are too small to draw either way.
