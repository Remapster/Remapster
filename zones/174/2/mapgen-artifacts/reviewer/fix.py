import re
p="out/report.md"; s=open(p).read()
a=s.index("Five of the seven"); b=s.index("W-08 leaves out")
s=s[:a]+"Six of the seven large boulders stand free on the sand: near (592, 1220), (616, 1198), (824, 825), (1020, 1427), (1088, 1218) and (1116, 1197); the seventh is the rock at the door in G-9. The four that the brief measures take 34 to 45 square yalms and rise about 3 to 4 yalm. "+s[b:]
a=s.index("The others are 1.9"); b=s.index("I agree with the handoff")
s=s[:a]+"The rest beside walked floor are 1.9 yalm or less, or up to 3.5 yalm where a drawn wall runs just off them; four of 2.2 yalm lie at the chamber walls. All are short. "+s[b:]
open(p,"w").write(s)
