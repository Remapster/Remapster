import re
p='out/report.md'; s=open(p).read()
s=s.replace('''# Report, map 74/7, round r0

First drawing. There were no remarks and no findings.
''','''# Report, map 74/7, round r1

## This round
- F002, fixed: each of the six doorways is a neck 5 px long and 8 px wide, where the data has it. The rooms stand apart again, each with its own wall, and the north chamber's south wall is back on its floor edge.
- brief.md changed only by the handoffs of round r0: nothing to do.
''')
s=s.replace("- Doorways at their true width (R-06), where the game map draws the corridors at full width.","- Doorways as short necks at their true width (R-06), where the game map draws the corridors at full width.")
s=re.sub(r"- Between two rooms the data.*?\n- The south wall of the north chamber.*?\n","",s)
s=re.sub(r"- `doors` says.*\n","- `doors` names only _22i, which lies in the floor and is no opening.\n",s)
open(p,'w').write(s)
