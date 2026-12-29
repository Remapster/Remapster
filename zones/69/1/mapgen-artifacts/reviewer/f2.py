import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The rock banks across the two big halls now have their ledges, each with a gap where the climb is gentlest, like those in the tunnels. Nothing else changed, all ways are open, and no finding is left."
d['changes']=[{"id":"F001","status":"fixed","why":"ledge-5 and ledge-6 in the west hall, ledge-7 and ledge-8 in the east hall stand on the top edge of the banks, meet the side walls and leave a gap of 8 px each, at a gentler stretch; reach finds no way closed."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r1 of 69/1

F001 is fixed: both hall banks have a ledge with a gap. No new finding, none open.

Unsure of:
- Whether people can climb the four rock banks from the low side. Heights and pictures cannot prove it; the walkable floor runs over all four, and the gaps in the halls are still about 55 degrees steep by the cartographer's measure. If the banks work one way only, each needs a red arrow (E-09), and the gaps should close. An editor who knows the zone could settle it.
- The game map draws none of the banks. Their lines rest on the heights and on W-05.

Judged and fine:
- Door _1x3 is flagged as walled through, but its box only reaches over the tunnel's two sides; the way is open.
- The drops still listed without a line are 2.3 yalms at most, at the foot of walls, on the flanks of the banks or on uneven ground.
""")
