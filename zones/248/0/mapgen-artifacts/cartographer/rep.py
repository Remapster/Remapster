p='out/report.md'; s=open(p).read()
s=s.replace("round r0\n","rounds r0 and r1\n",1).replace("No feedback and no findings came with this round.","## Round r1\n- F001, partly: the two cliff-top lines beside the gate road run on to y 736, thin from y 818 on like the road's sides. They end without a fade, which the drawing cannot give them.\n- brief.md changed only by my own handoff notes; nothing else in the drawing changed.")
open(p,'w').write(s)
