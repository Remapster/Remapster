p='out/report.md'; s=open(p).read(); i=s.index(" `svgq drops`")
open(p,'w').write(s[:i]+" `svgq drops`: 12 edges of 1 yalm without a line, all round the two square platforms at (938, 874) and (1174, 1108), which are the decorator's; 5 more are high on the walls with a drawn line just off.\n")
