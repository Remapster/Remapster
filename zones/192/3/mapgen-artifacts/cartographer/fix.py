p='scratch/draw.py'; s=open(p).read()
s=s.replace('c("floor-5",1164,986,1196,998)','c("floor-5",1164,986,1196,998).replace("/>",\' data-covered="no"/>\')'); open(p,'w').write(s)
p='out/handoff.json'; s=open(p).read()
s=s.replace("so its two jambs are only about 2 px each.","so its two jambs are only about 2 px each and hardly show beside the corridor walls.")
s=s.replace("is left out on purpose.\"","is left out on purpose. Its sides are set solid, as on the game map and at the other three ways.\"")
open(p,'w').write(s)
open('out/report.md','w').write("""# Report, map 192/3, round r0

No remarks and no findings were open.

## Drawn
- Built walls and laid floor throughout, all on floor-L0. No upper floor and no hidden walls.
- The walls of the corridor with stairs in the east, where the traced lines are broken, along the floor edge. Its two outer corners are bevelled, as the walls inside are.
- The archway between the stairs and the small upper room as a ledge: a 6 yalm drop, one way, which the game map does not show.
- The two pillars of the great hall as closed squares. The game map leaves them out.
- The three passages open, each with a short way past.

## Moved or left out on purpose
- The south corridor's last leg is widened by 1 px a side to the width of the other corridors.
- The way to West Sarutabaruta goes straight on east past the zone line, as on the game map. In the data it turns north at about x 1184.
- The dome in the round hall has no wall line. It is left to the decorator as a landmark.
- Column bases and small bumps along the walls.

## Unsure
- Whether the way past the exit should follow the game map (east, as drawn) or the data (north).
- Whether the dome should have a wall line too, as people must walk round it.
- The door north of the great hall is nearly as wide as its corridor, so it hardly shows.
- The stairs climb nearly 18 yalms, but the height tone hardly shows it: the least span the tone allows is wider than this map's heights.
""")
