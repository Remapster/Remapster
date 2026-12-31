import json
p='out/drawing.svg'; s=open(p).read()
a='M1437,1129 L1438,1132 L1450,1133 L1451,1126 L1451,1120 L1439,1119 Z'
assert s.count(a)==2
open(p,'w').write(s.replace(a,'M1437,1127 L1438,1130 L1441,1132 L1445,1133 L1449,1131 L1451,1126 L1449,1121 L1444,1119 L1440,1121 L1440,1124 Z'))
json.dump([{"id":"F004","reply":"fixed","text":"The corners are cut: wall-28 now follows the rounded rock of the full trim with ten uneven points, at the same place and size (1437 to 1451 by 1119 to 1133). The hole in floor-4 has the same points.","changed":["wall-28","floor-4"]}],open('out/replies.json','w'),indent=1)
p='out/handoff.json'; s=open(p).read()
b=" A rock stencil from the last run on one of them would double it: finding F001."
assert b in s and "Ten are new this round, ids" in s
open(p,'w').write(s.replace(b," No rock stencil belongs on them (F001, settled).").replace("Ten are new this round, ids","Ten are new in this run, ids"))
p='out/report.md'; s=open(p).read()
c="- The decorator's last drawing had rock stencils on some of these rocks (F001). They would double the new outlines.\n"
assert c in s
s=s.replace(c,'').replace(', round r0\n',', round r1\n').replace("three remarks by Bev, no findings.","three remarks by Bev, done in r0, and one finding in r1.")
s=s.replace("## Also changed","## The finding\n\n- F004: fixed. The rock wall-28 (K-9) looked like a square box; its outline now follows the rounded rock, at the same size.\n\n## Also changed")
open(p,'w').write(s)
