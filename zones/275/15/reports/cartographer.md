# Report, 275/15, round r0

No remarks and no findings were open. First drawing of this map.

- Drawn: two halls, two rings of four chambers, the corridors between them. One level, laid floor, built walls. The rings have the same drawing.
- **Width.** The walls follow the inner traced lines: corridors 12 px wide, chambers 44 px across. The floor slab in the data is wider (18 and 54 px), and so is the game map, but in 3D the walls stand inside it.
- The passages to 275/13 and 275/14 are open, each with 34 px of way past it.
- Both ways past are ordinary corridors, so the one to 275/13 has `data-covered="no"`: compose had dashed it, and not the other.
- Left out on purpose: the cornices, brackets, blind doorways, corner slabs, wall feet, small posts and the low platforms in the halls. `svgq.py finish` therefore still lists drops in the halls with no line.
- `lint`, `reach` and `doors` report nothing. The three heights for the tone are not set by hand.

Unsure of:
- Whether the editors would rather have the wider corridors and chambers of the game map.
- The passage to 275/13 is 12 px wide between the walls; the brief measures 11.5 yalm (18 px) with the slab.
