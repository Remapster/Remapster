p='out/report.md';t=open(p).read()
t=t.replace("round r0\n\nNo remarks and no findings in this round.","round r1\n\n## Findings\n- F001, fixed: the way down to 242/102 is shorter, lies against the ramp's inner wall and ends square before the basin; the dashed stub is gone.\n- F002, fixed: the way up to 242/104 is shorter in the same way, keeps its full width and leaves the basin's wall whole. For this the floor now has one even height tone.")
a=t.index("- Heights set for the tone");b=t.index("\n\n## Left out")
t=t[:a]+"- Heights set for the tone: lowest -4, main floor 26, highest 116, which gives one even tone."+t[b:]
a=t.index("- The east ramp past the cut");b=t.index("- There is no game map")
t=t[:a]+"- The even tone: the west ramp climbs 15 yalms and no longer gets lighter. A lighter ramp brings back the bite in its end (F002), as compose takes the tone of the nearest floor for the way.\n- The ways past the ramps are only about 35 px long, close to the least the style guide asks for.\n"+t[b:]
open(p,'w').write(t)
