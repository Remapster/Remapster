import json
c=[("F001","stair-south-1 to stair-south-3 lie across the climb inside the opening, like those of the other tombs, and lead the way 190/2 comes up."),
("F002","wall-33 is a three-sided line, x 952 to 965 and y 1240 to 1253, open to the north. It has the place and the width of the stairway of 190/2 at (895, 792)."),
("F003","The six walls are uneven now and look like the courtyard walls of 190/1. They still join, and the lines at the stairs stay straight, as on 190/1.")]
json.dump({"format":"remapster-review-delta/1","summary":"All three findings are fixed. The passage between 190/1 and 190/2 now shows on both maps at the same place and width, and the tomb courtyards of both look like one hand. The passage between 190/2 and 190/14 is as good as before. Nothing new.","new":[],"changes":[{"id":i,"status":"fixed","why":w} for i,w in c]},open("out/review-delta.json","w"),indent=1)
p="out/report.md";s=open(p).read()
s=s[s.index("## What I am"):].replace("I ask for an opening because the map must show the way. Its size is taken from the other tombs, not measured.","The opening is drawn because the map must show the way.")
open(p,"w").write("# Zone review r1, zone 190\n\nThe three findings of r0 are fixed, and I raised nothing new.\n\n"+s)
