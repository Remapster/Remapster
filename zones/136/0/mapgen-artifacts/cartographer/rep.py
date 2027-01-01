p='out/report.md';s=open(p).read()
i=s.index('## Done in earlier runs')
new='''# Beaucedine Glacier [S], map 136/0, round r0 of the regeneration run

There were no open findings. One remark was new, the other two still hold.
- dry-hollows-pits: wall-1 (1232, 848), wall-2 (944, 1328) and wall-3 (1040, 1104) have data-pit="1" again, and the preview fills all three brown. Their lines and the holes in floor-1 are the same as before and match exactly. The handoff `ponds` is now `pits`, and says that no pond fill belongs there.
- The ticket, R-03: I looked at both gates again in mg view. At _3s1 (911, 832) and _3s0 (1104, 1344) a black iron gate stands shut across the way, between two posts that reach to the cliffs. Walls and floor already go on through both, so the drawing needs no change. The two thin lines are the decorator's; the handoffs gate-north and gate-south give the place and width.
- north-east-terrace-no-floor: the high terrace in J-7 is still bare paper, with every line round it.
- tower-rings-out: still nothing of the plan of the six towers is drawn.

Nothing else in the drawing changed.

'''
s=new+s[i:]
s=s.replace('## Unsure\n','## Unsure\n- The brief still lists the three hollows as deep water, and W-12 says both things. The remark decides it for this map.\n')
open(p,'w').write(s)
