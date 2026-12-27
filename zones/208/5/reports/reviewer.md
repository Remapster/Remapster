# Review r0 of map 208/5 (Quicksand Caves)

No findings. All 34 cells were looked at beside the height map, the texture and the game map.
Checks: both exits reachable, all 12 doors open, both labels clear, no leaders, lint finds nothing.

What I am unsure of:

- **The six round floor plates** (plate-north, plate-west, plate-east, plate-south, plate-northwest, plate-southwest). The game map does not draw them; they are real, at the right places, and easy to read. My data show this map only, so I cannot say whether the zone's other maps have such plates (Z-01). The editors may want to settle it for the whole zone.
- **Sand in the west chamber** (F-7). The west half of its floor is sand, but its walls are laid stone. It is drawn as laid floor. F-01 could be read the other way; the chamber reads well as it is, so I raise nothing.
- **The ways past the two exits** are drawn as short pieces, though the data have floor further on. E-02 allows this, and the game map ends there too.

Drops: what `measure.py drops` lists beside walked floor is the ways past the exits, pedestals, pillars, rubble, tunnel rocks and cracks. None needs a line (W-05, W-08).
High floor pieces: 3D views in the northwest hall, the cross hall and the west chamber show cornices and arch tops, with no way up. I did not look at every hall in 3D.
