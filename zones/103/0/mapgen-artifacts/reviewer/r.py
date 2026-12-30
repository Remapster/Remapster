p='out/report.md'; s=open(p).read()
a=s.index('# Review'); b=s.index('## Routes')
s='''# Review r1 of map 103/0, Valkurm Dunes

The 12 cells of this round looked at (all 74 in r0). F006 is fixed; no new finding, none open.

## What the ticket asks for

**Done.** The decorator moved `palm-selbina-1`, `palm-selbina-2` and `palm-selbina-3` to the open sand east of the road (H-8). The road is seen without a break from the outpost to its end at about 916,1086, and the nearest frond ends about 11 px from it. The group is clear of the cliff and the ledge. Nothing else on the map changed.

No other palm covers a road. The nearest is `palm-oasis-2` (I-7), whose frond ends about 2 px above it.

'''+s[b:]
import re
s=re.sub(r'- Outpost to Selbina,.*\n','- Outpost to Selbina, by H-7, H-8, G-8, G-9: walked again in r1; clear, the road leads the eye to the way south and the exit is open. F006 was raised here in r0.\n',s)
s=re.sub(r'- Main dunes to Siren Sands,.*\n','- Main dunes to Siren Sands, by H-8, I-8, I-9: walked again in r1; clear, with room on all sides of the moved palms. The dashed stub ends blind in the data too.\n',s)
s=re.sub(r'- \*\*Where the palms go\.\*\*.*\n','- **The palm group\'s place.** It stands some 50 to 60 px east of where the game map has it, as there is no room nearer that keeps the road free.\n',s)
open(p,'w').write(s)
