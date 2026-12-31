# Review r0 of 160/2, Den of Rancor, for the regeneration ticket

All 43 listed cells looked at. Both new remarks are followed, F001 is fixed, nothing new is raised.

- chamber-behind-exit-out: the round chamber is gone, floor and walls. The way runs on from the zone line at x 496 to x 464 and fades out there.
- chamber-exit-arrow: the brown arrow starts at the end of that way, at about (464, 525), points west, and the name stands beside its head.
- F001: the hard edge at y 448 went with the chamber.

## Routes

- Exit to the Sacrificial Chamber to the north hall, by D-4, E-4, E-5, E-6, F-6, F-7: open all the way, through the narrow gate at (640, 592). Clear.
- North hall to the passage to 160/1, by G-7, H-6, I-6, I-5: open, fades out at the end. Clear.
- North hall to the south hall, by H-8, H-9, H-10: open. Clear.
- North hall round the west loop to the south hall, by G-9, F-9, F-10: open at both ends. Clear.
- Passage from 160/6 into the south hall, by I-9, I-10: ledge and red arrow, down only. Clear.
- Passage from 160/4 into the south hall, by F-12, F-11: ledge and red arrow, down only. Clear.
- Passage from 160/3 into the south hall, by G-13, G-12: ledge and red arrow, down only. Clear.
- South hall to the southeast chamber, by I-12, J-13, K-13, L-12: open, and round the pillars. A dead end, as on the game map. Clear.

## What the checks flag and why it is fine

- Doors _4g3 to _4g6 are the four lantern posts south of the gate, _4gc is at the lantern tower. None is a way through a wall.
- Drops: those I compared with the texture in the tunnels, at (695, 768), (767, 840), (882, 1153), (1260, 1640) and (896, 1596), are timber frames over the way. Most others are the sides of standing stones. I did not look at each small one by itself.
- Barriers in the southeast chamber: they form an almost closed ring from pillar to pillar. The 3D views show arches overhead, posts in some gaps and floor running on behind, and `reachable.geojson` has the gaps and the floor behind the pillars as reached on foot. So the gaps stay open.
- N-13: the game map has only its compass there.

## What I am unsure of

- The exit's arrow lies a little below the middle of the way's end (y 525, the middle is at about y 514). The remark gives that spot, so I did not raise it.
- The walk behind the pillars of the southeast chamber: `stops.geojson` has two short unseen walls, near (1425, 1619) and (1453, 1646), right in the gaps between a pillar and the outer wall on both sides of the tunnel's mouth, and calls what lies behind them unreached. `reachable.geojson` says people get there. The data disagrees and nobody has tried it in the game, so I raised nothing. If the walk is closed, the gaps would need a line.
- The tone hardly changes, though the gate hall lies some 10 yalms below the main hall and the three high tunnels some 10 above it. An earlier review took this as the result of H-01, and I left it so.
