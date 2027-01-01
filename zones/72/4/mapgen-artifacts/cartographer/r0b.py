p='out/handoff.json';s=open(p).read().replace("drops down;  svgq","drops down; svgq");open(p,'w').write(s.rstrip()+"\n")
p='out/report.md';s=open(p).read()
a=s.index("# Report");b=s.index("## What is drawn")
s=s[:a]+"""# Report, map 72/4, round r0 of the regeneration ticket

The map was finished before; this round changes one thing, for the remark ticket-2026-12-31.

## The remark
- ticket-2026-12-31, done: the outer walls of the low court (H-7) are pale now, as nobody gets there. These are three lines, wall-1 (the curved north wall), wall-tb05b3 and wall-t11b8c (the short sides), each with data-unreached="1". The ledge, the walls of the hall and the floor are as they were. No arrow was added.

"""+s[b:]
i=s.index("- How people leave the low court");j=s.index("- Whether door _20n")
s=s[:i]+"- The two columns in the low court, at (996, 922) and (1052, 922), keep full lines: the remark asks for the outer walls only, while F-03 speaks of every wall of such a part. The other maps of the zone are not in this folder, so whether they look the same there is for the reviewer to compare.\n"+s[j:]
open(p,'w').write(s)
