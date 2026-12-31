# Survey of Full Moon Fountain, 170/102, r0

**One trim, `cave`.** It shows the cave and both tunnels in one picture; no walkable floor lies over other floor. The cover passes: 98.3% visible.

- `cut`, 3 yalms over the floor: takes away the rock ceiling. At 5 yalms the tunnel ceilings hide floor and the cover falls to 93.6%.
- `notfloor`, the three stone domes: their tops counted as an upper level, but nobody gets up there.
- `keep`, the same domes: without it the cut slices their tops off. The floor data under them stays hidden, which is most of the missing 1.7%.

**Removed, and worth knowing:** a carved stone spout that hangs from the ceiling over the pond.

**Feedback and findings:** none this round. There is no game map to compare with.

## Wall lines

Most of the natural rock wall has no line. I tried `reach_yalm`, `waist_yalm`, `gap_yalm`, `jump_yalm`, `shortest_line_yalm`, `cliff_drop_yalm`, `ignore_objects_sq_yalm` and `smoothing_px`, and cuts at 1.5, 5 and 7 yalms. Nearly all changed little or nothing. `reach_yalm` 5 with `shortest_line_yalm` 4 gave 7772 px of line instead of 2164, but many lines run falsely across open floor, and it took over 9 minutes. I kept the defaults; the cartographer has to draw the rock wall by hand.

## Unsure

- Whether people get to the north part of the cave. Ledges of about 2.5 to 3 yalms close it off on both sides and the data calls it out of reach. It is shown in full.
- What lies past the south tunnel: it ends open, with no exit or passage in the data.
- Whether the domes are closed in the game as well. I saw no opening in the 3D views, but the data counts the floor under them as reached.
