# Maze of Shakhrami, map 198/15: cartographer, r0

## Remark ticket-tone (F001): followed in part

The tone heights are now lowest -80, main 0, highest 40. Only these three numbers changed in the drawing; every shape is as it was.

- The remark's example, -20 / 0 / 40, is not possible: `mg tone` keeps at least 120 yalm from lowest to highest, and used -40 / 0 / 80 instead. With that, the dark part at H-8 grew a little, and the climbs at F-5 and C-9 stayed plain.
- With -80 / 0 / 40, one step is 10 yalm upward and 20 downward. The climbs to all three exits are lighter: Attohwa Chasm (F-5), Tahrongi Canyon (C-9) and Buburimu Peninsula (M-10, two steps). The chambers stay plain.
- **The price: the way down at H-8 does not show.** It had a faint darker end with the old range (-60 / 0 / 60), and that is gone. The tunnel at L-7 (-10 yalm) is plain, as before.
- Of the nine ranges compared, none shows H-8 and the climbs at F-5 and C-9 together. H-8 needs a step under 20 yalm downward, those climbs one of about 10 upward, and the two steps always add up to at least 30.

If H-8 matters more than the climbs, `mg tone 198/15 --lowest=-40 --main=0 --highest=80` is the other choice. To have both, the minimum of 120 yalm in mapgen would have to be lower.

No findings were open. The rest of this report is from the run of 2026-12-27 and still holds.

## Drawn
- The west and the east caves as natural floor with natural walls, from the walkable floor and the traced lines. Nooks and bone or rock splinters are smoothed away.
- Three exits and eight passages, open. Each way runs on 32 to 40 px. The ways to 198/16 follow the first bend of the real tunnel, drawn gentler than it is.
- Three ledges across tunnels, at (1262,737), (1390,927) and (1455,1121), 6 to 7 yalm high. The brief and the game map do not name them.
- The raised ground at (890,866) as a ledge with two gaps, where ramps lead up.
- Five pits.

## Left out on purpose
- Traced lines on rock scraps outside the walls: wall-t71070, wall-te8cda, wall-t50156, wall-t0562e, wall-t38da6. Also wall-te511d, a 7 px stub.
- Upper-level pieces, bone huts, fossils and pillars. Most drops that `svgq.py finish` still lists are these, or the sloping feet of the cave walls.
- A room for the floor behind door _nio: it is ordinary cave, and the door is the mouth of a bone hut.
- The data's floor further out than the ends of the exits.

## Unsure
- The pits: they have a closed bottom in the data, but the game may still move people who step in. Then they are holes, not pits.
- That the three ledges cannot be climbed comes from their height, not from a test in the game.
- The voidwatch rift marker at (1176,1040) is 17 px off the floor.
