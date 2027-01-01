import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="A small, clean map with every way open, but it does not have the line this run is for: no role ran and the drawing is the one of the last review. F001 stays open: in the round room one outline still runs round the half dome and the half-round opening."
d['changes']=[{"id":"F001","status":"open","why":"Not done. wall-t3e60f is as before and no line runs from (743,1014) to (743,1034); no role ran since it was raised. Height and texture still show two things that meet in a straight edge at x 743 over exactly that length. The regeneration ticket asks for the same line: a built line between the two points, ending on the outline at both ends, without fill and without a hole or pit mark."}]
json.dump(d,open(p,'w'),indent=1)
p='out/report.md'; s=open(p).read()
s=s.replace("One new finding, low: the shrine in the round room (F-8). Nothing else to change.",
"The map does not have the line the regeneration ticket asks for, from (743,1014) to (743,1034) in the round room (F-8). No role ran, and drawing.svg, decor.svg and labels.json are those of the last review. F001 stays open for the cartographer. Nothing new was found.\n\nF001 is low, and with only low findings the loop ends. So the cartographer must be sent to it on purpose, or the run ends without what it was opened for.")
s=s.replace("## Unsure\n","## Unsure\n\n- That 9/102 already outlines the opening of its shrine (Z-01) is the ticket's word; that map is not in this sandbox.",1).replace("sandbox.\n\n- The shrine","sandbox.\n- The shrine")
open(p,'w').write(s)
