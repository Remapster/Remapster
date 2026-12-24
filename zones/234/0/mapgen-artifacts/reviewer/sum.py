import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The town reads well and follows the game map: exits are open, Ore Street's ramp, trench, bridges and walkways fit both height layers, and every building and name is there. One fault is left: the steep bank between the ground before the Zeruhn Mines and the ramp up to it has no line, so the map shows a step across that people cannot take."
json.dump(d,open(p,'w'),indent=1)
print(len(d['coverage']),len(d['new']))
open('out/report.md','w').write("""# Review r0 of 234/0, Bastok Mines

One finding, medium, for the cartographer: the bank beside the ramp to the Zeruhn Mines (D-7/d3) has no line.

## Unsure of

- **Where that line should start.** The bank fades out to the north. I put the start at about y 902 to 906, from the heights and the gaps in the walkable floor; I did not look at it in 3D.
- **Leaders.** Deegis's Armour, Boytz's Knickknacks and South Auction House cross more lines than N-11 allows. They run as on the game map and I saw no better place for the names, so I raised nothing. An editor may see it differently.
- **High ground.** The yard east of the Depot (8 yalm) and the lane west of it (up to 14) have the same tone as the street. mg tone needs 120 yalm from lowest to highest, so making them lighter would cost the darker tone of the Ore Street trench. I kept the trench.
- **The stairwell in Ore Street** (I-6) is a second way down, hidden under gold by R-06. Players see only the ramp.

## What the checks print, and why it is no finding

- Doors: all lie in gold buildings, where no door shows (R-06).
- Reach: the Mog House exit has three narrow doors, which the check does not count as its mouth. The trench goes on under its bridges. The other islands are gold shapes, the plinth and the strip beside the stables.
- Loose ends: cliff lines that taper, the ends of stairs and decks, and the gallery under its gold ends.
- Drops: slopes, clutter on the decks, and floor under gold. The check does not list the bank of the finding, as it falls over about 2 yalm.
""")
