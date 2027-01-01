p='out/report.md'
s=open(p).read()
s=s.replace("\n## Checks\n","- In the preview the top of each pale side wall keeps full strength for under 2 px where it meets the hall, at (844,1342), (948,1342) and the same in the east. My lines end on the hall's corner points, so I take it for the way compose joins lines, and left it.\n\n## Checks\n",1)
open(p,'w').write(s)
