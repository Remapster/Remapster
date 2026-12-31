import re
p='out/report.md'
s=open(p).read()
s=s.replace("# Report, map 27/3, regeneration run, round r0\n","""# Report, map 27/3, regeneration run, round r1

## Round r1

No remarks and no findings for the decorator. The floorplan changed only at the ends of the two east corridors, which a wall line closes now (F004). That settles the question of a red arrow there: none is needed. Nothing drawn by the decorator touches the change, so the decor and the labels stay as they were.

## Round r0
""")
s=re.sub(r"- Whether people can drop off.*\n","",s)
open(p,'w').write(s)
