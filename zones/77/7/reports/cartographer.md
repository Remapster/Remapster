# Nyzul Isle, map 77/7: cartographer, r0

No remarks and no findings were open. The map has no game map, so shapes come from the texture and height maps and the 3D views.

- Drawn: eight square chambers with one outline for all (T-07), three straight corridors with stairs and six bent ones, all on laid floor with built walls.
- Every doorway between a chamber and a corridor is open at its true width of 26 px, the two doors at L-8 included.
- Three doorways are closed: west of D-6, D-10 and H-8. The wall runs across at the door.
- Left out on purpose: the blind stubs behind the chamber walls, the half pillars along the walls, shallow panels, the jogs at the corridor ends, and the moulding the data calls level 1.
- No ledge anywhere: the platform in H-8 is 1 yalm high and those in D-6 and D-10 0.5 yalm. Pools, pillars and stairs are handed to the decorator.

## Unsure

- H-8: whether people can step up the platform from every side. It has no line either way, by W-05.
- The three closed doors: the data gives no exit there. If one opens in the game, its wall line must go.
- `measure.py drops` could not run: it stops with a TopologyException at (1398, 1240), from the floor data. I looked for drops in the steps picture and along lines of heights instead: there are none but at walls and pillars.
