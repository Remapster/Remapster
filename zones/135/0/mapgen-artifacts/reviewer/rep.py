p='out/report.md'; s=open(p).read()
a,b=s.split('## Routes'); 
a="""# Review r1 of 135/0

The name Outpost (H-9, I-9) and its leader are gone, so F002 is fixed. Nothing else on the map changed since r0. The three closed ways (D-7, F-7, J-9 with K-9) stand as they were.

F001 stays open, low, for compose: a gap between dashes falls on the tip of the tunnel's closed end.

"""
b=b.replace("- Snowfield to Outpost, H-9: the leader ends on open ground with nothing there; raised.","- Across the snowfield at H-9 and I-9, where the name Outpost stood: open ground, no mark left; F002 cleared up.")
i=b.index("- Whether the editors"); j=b.index("- E-11 asks")
b=b[:i]+"- Whether the editors want the name Outpost in Dynamis too. The original's label cited the remark outpost-name, which neither the decorator nor I have for this map.\n"+b[j:]
open(p,'w').write(a+'## Routes'+b)
