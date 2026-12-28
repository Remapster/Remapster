p='out/report.md'; s=open(p).read()
s=s.replace("The new ones are listed below.","Those by the courtyard's south wall lie right on wall-tcdd6d, which the map shows. That wall is now a closed polygon, and so is wall-t73383, whose drops were listed in r0 too: measure.py seems not to count polygons as drawn lines. I did not look into its code.")
open(p,'w').write(s)
