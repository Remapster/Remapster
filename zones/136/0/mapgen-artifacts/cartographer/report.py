p='out/report.md'; s=open(p).read()
i=s.index('There were two remarks'); j=s.index('## Done in earlier runs')
s=s[:i]+'''There was one finding. Both remarks were done in earlier runs and still hold.
- F009: the three hollows wall-1, wall-2 and wall-3 have no pit mark any more, as the floor data has deep water in them (W-12). The lines are the same. At wall-1 and wall-2 the edge of floor-1 was up to about 1 px beside the line and now lies on it. Until the decorator fills them as ponds they show bare paper.
- The ticket, R-03: I looked at both gates in mg view. At _3s1 (911, 832) and at _3s0 (1104, 1344) a black iron gate stands shut across the way, between two posts that reach to the cliffs. Walls and floor already go on through both, so the drawing needs no change. The two thin lines are the decorator's, and the handoffs gate-north and gate-south give the place and width.
- north-east-terrace-no-floor: the high terrace in J-7 is bare paper, with every line round it.
- tower-rings-out: nothing of the plan of the six towers is drawn.

Nothing else in the drawing changed.

'''+s[j:]
s=s.replace('- Three pits are marked as pits, and three small shafts as holes people can drop through.','- Three small shafts are marked as holes people can drop through.')
s=s.replace('## Unsure\n','''## Unsure
- Whether a player opens the two gates by examining them, or needs something for it. The pictures do not say; it decides whether the space between the lines stays plain.
- `svgq finish` still lists 30 loose ends and 142 drops with no line. I changed none of those lines and did not go through the lists again in this run.
''')
open(p,'w').write(s)
