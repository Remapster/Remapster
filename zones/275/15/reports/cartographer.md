# Report, 275/15, round r1

- **F001, fixed.** The corridors are 18 px (11.5 yalm) wide and the eight chambers full octagons 54 px across, both on the edge of the walkable floor. In r0 I had put them on the visible wall faces, which stand 3 to 5 px further in; that did not match the other maps of the zone.
- The way narrows to 12 px only at the two doors, `_pmc` to 275/13 and `_pmb` to 275/14.
- The halls keep their outline; their corridor mouths are wider. The waist of the middle hall keeps its diagonal walls.
- Both ways past the passages are 34 px long. The one to 275/13 has `data-covered="no"`, so that both have solid sides.
- Left out on purpose, as in r0: cornices, brackets, blind doorways, corner slabs, wall feet, small posts and low platforms. `svgq.py finish` therefore still lists drops in the halls with no line.

Unsure of:
- F001 speaks of doorways. I took it to mean the two doors, and left the archways without a door as wide as the corridor.
- I cannot see 275/13 and 275/14 from here, so whether the doorways match theirs is for the reviewer to check.
