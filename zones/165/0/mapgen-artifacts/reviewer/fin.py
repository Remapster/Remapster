import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The west corridor is now floor to its end and closed by a wall at x 440, as the ticket asks; the 3D view shows a blank wall there. The rest is clear and matches the data: two halls, two walks with stairs, the round arena, one named exit with its arrow. No fault found."
d['remarks']={"cartographer:ticket-2026-12-31":"followed"}
d['coverage'].update({
"K-8":"gap between the pillar rows open at x 1402 to 1410, galleries closed off and pale outside, upper stairs thin, braziers clear of the walls",
"L-8":"door _4l0 open, the covered way past the exit is dashed and fades out, the arrow starts beyond it on free paper",
"K-9":"pale outer wall of the south-east gallery only, no gap",
"L-9":"only the pale corner of the same gallery (wall-7), closed"})
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 165/0, Throne Room

No findings. All 22 cells were looked at. This run is for a regeneration ticket about the west corridor.

## The ticket

- `cartographer:ticket-2026-12-31` is followed. The corridor behind the west door (C-8, D-8) is plain floor with solid sides and ends at a wall at x 440. The fade and the dashes are gone.
- Checked against the data: the 3D view from (480, 1024) to the west shows a blank rock wall, and the texture ends at x 440. The brief has no exit there, so the wall is right (E-01).

## Routes

- Castle Zvahl Keep exit to the arena, L-8, K-8, J-8, I-8, H-8: open all the way, both flights of stairs read as stairs; nothing raised.
- Arena to the west door, H-8, G-8, F-8, E-8, D-8: open all the way, mirrors the east side; nothing raised.
- West door to the corridor's end, D-8, C-8: a dead end, and the map shows it as one; nothing raised.
- Galleries behind the pillar rows, E-8 and K-8: closed by the full line in front, pale outside; a player sees there is no way in.

## Cleared up

- lint, reach, doors, drops, labels, leaders and decor-check are clear. The four cut-off spots of reach are the galleries, which the cartographer's handoffs explain (F-03).
- The floor has one tone although the halls lie 6 yalms above the arena: the tone steps are 15 yalms, and a map with little height hardly changes colour (H-01).
- The floor data stops at x 472, 8 yalms before the wall. Texture and 3D view show floor up to the wall, so the longer floor is right.
- There is no game map, so landmarks could not be compared with one.

## Unsure

- Whether the game carries players from the west door into the battle on 165/101. The cartographer asks the editor this. If it does, the red dashed line (E-13) comes from the zone's jumps; the corridor stays closed. I did not look at the data of 165/101 myself.
- The row of small spikes (E-8/c2, c3 and K-8/b2, b3) has gaps between the spikes in the 3D view, as the last run's review saw. That nobody gets through rests on the walkable data, not on a try in the game.
""")
