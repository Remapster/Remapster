p='out/report.md'; s=open(p).read()
s=s.replace("# Garlaige Citadel [S], map 164/3, rounds r0 and r1\n","""# Garlaige Citadel [S], map 164/3

## This run (regeneration ticket), round r0
- north-way-covered: done. The floor of the way past gate _4k9 (floor-3) has data-covered="yes". In the preview its sides are dashed from y 960 north and fade out; its shape and open end are unchanged. In 3D the gate fills the way.
- The three ledges of the two low wooden stages in the cave (ledge-8, ledge-9, ledge-10) are gone. No remark asked for this: the style guide's W-05 now says that a wooden stage up to about 1.5 yalms has a line only where the game map draws one, and names this map. The stages are 1.1 and 1.4 yalm high, and the game map does not draw them.
- Everything else is as it was.

Unsure:
- The west way past door _4kv keeps its solid sides, as F001 and F004 asked, so the two ways to 164/2 now look different. The remark names the north way only. The west door also shuts its way, so an editor may want both alike.
- W-05 asks for the stages alike on all maps of the zone. I cannot see the other maps from here.

# The last run, rounds r0 and r1
""",1)
s=s.replace("- The two wooden stages in the cave have a ledge where they drop more than 1 yalm.\n","- The two wooden stages in the cave had a ledge where they drop more than 1 yalm (taken out in this run).\n")
s=s.replace("- The ledge of the south stage is shorter than the real one, so that it does not close off the cave's end.\n","")
s=s.replace("- The two stages: the game map does not draw them, and their drops are only 1.1 and 1.4 yalm.\n","")
open(p,'w').write(s)
