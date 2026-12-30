# Review r1 for regeneration ticket #329, Bhaflau Remnants, map 75/2

F004 is fixed, and with it the ticket. One new finding (low, compose): a dark stub of 2 px at a joint in G-7 and I-7. The 14 cells this review needed were looked at; the other 11 did not change since r0.

## The ticket

The curved ends of the two north halls (G-6, I-6) now read as a part nobody can reach (F-03): their walls are at half opacity, and the ledge towards the hall is dark, with its shadow below. No red arrow stands there, rightly: `stops.geojson` has an unseen wall along the whole edge that stops people both ways.

F004 is no duplicate of F003. That one was about corners in the arcs, this one about ground out of reach.

## Routes

The map has no exits; people come and go by teleporter. I started at the centre teleporter, where people arrive.

- Centre teleporter to the ring of chambers: H-10, H-9, G-9 / I-9, H-8. Open, stairs clear.
- Ring to the northwest hall: G-9, F-8, F-7, G-7, and on to its teleporter in G-8. Open. The curved end in G-6 is pale and shut off by its ledge: clear since r1.
- Ring to the northeast hall: I-9, J-8, J-7, I-7, and on to its teleporter in I-8. The same for I-6: clear since r1.
- Ring to the southwest hall and teleporter: F-9, G-9, G-10, G-11, H-11. Open.
- Ring to the southeast hall and teleporter: J-9, I-9, I-10, I-11, H-11. Open.

## What the checks flag, and why it is fine

- 6 loose ends: the sides of three true doorways (wall-39, wall-27, wall-82).
- 8 doors with "no line": each has its 8 px opening about 3 px beside the middle of the door, as one line stands for a double wall.
- 21 drops with a line just off: window pillars, pillar feet and posts, which get no line (W-05).

## What I am unsure of

- **Floor or no floor in the curved ends.** The ticket objects that they are drawn as floor. The floor is still there, as F-03 and the game map have it; only the walls are paler. F-03 also says an editor decides where the data and the game map disagree. If the editors want bare paper there, they must say so.
- **The unseen wall** comes from a simulated walker. Nobody has tried it in the game, as far as this folder says.
- **Other maps of the zone.** Halls of the same shape there (F003 names 75/5) should get the same drawing; I cannot see them.
- **Plinths, column and teleporters** still need a comparison with 75/1 and 75/4 (F001, F002).
