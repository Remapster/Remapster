# Maze of Shakhrami, map 198/16: cartographer, r1 of the ticket run

## This round

**F006, fixed:** three more rock pillars have an outline, wall-20 to wall-22 in the table. They fill the boxes the reviewer gave. The first ten are unchanged.

## The round before

**ticket-2026-12-31, done:** all ten rock pillars it lists have a closed natural line, with bare paper inside and no mark of a hole. In the 3D view each is solid rock from the floor up.

| line | cell | pillar at | size (px) |
|---|---|---|---|
| wall-10 | I-7 | (1161, 895) | 12 x 11 |
| wall-11 | I-8 | (1189, 1031) | 10 x 10 |
| wall-12 | I-8 | (1143, 1059) | 12 x 12 |
| wall-13 | I-8 | (1166, 1070) | 10 x 10 |
| wall-14 | I-8 | (1102, 1079) | 12 x 12 |
| wall-15 | I-9 | (1126, 1089) | 12 x 12 |
| wall-16 | J-8 | (1339, 1025) | 10 x 10 |
| wall-17 | J-9 | (1308, 1116) | 10 x 11 |
| wall-18 | K-8 | (1371, 1025) | 12 x 12 |
| wall-19 | K-8 | (1406, 1032) | 10 x 10 |
| wall-20 (F006) | I-7 | (1141, 891) | 13 x 13 |
| wall-21 (F006) | I-8 | (1202, 1013) | 12 x 10 |
| wall-22 (F006) | K-8 | (1358, 1038) | 10 x 10 |

The floor, floor-2 and floor-3, has an opening under each. No other line moved.

The handoff is brought up to date: the two tunnel clefts are pits now (F002), and the pillars are no longer all listed as left out.

## Left out on purpose

- Bones, burrows and shells, as the ticket says.
- Four small rocks: (1147, 1093), (1151, 1034), (1220, 1026) and (1394, 1012). They are low or narrow, and F006 leaves them out too.

## Unsure

- **The size of the outlines.** They follow the gap in the height map, as the ticket measured. On the texture map the foot of most pillars is 2 to 4 px narrower.

## Checks

`svgq.py finish` finds every way reachable. It still names one sliver of floor at the pit wall-8, five doors at the den, and drops with no line; I did not go through those. The sliver and the doors lie on lines this run did not touch.
