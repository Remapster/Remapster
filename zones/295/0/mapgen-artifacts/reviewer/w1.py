import json
d={"format":"remapster-review-delta/1",
"summary":"The two names of ways into Dynamis are gone with their leaders, and nothing else changed. The map is its approved original with the four ways out closed and the names taken out that do not hold here. No findings are open.",
"remarks":{},
"coverage":{
"J-7":"No change; walkway, sunken street and gold as in the original.",
"K-7":"No change; the gold block has no name, rightly.",
"G-8":"No change; the Depot, its name and the covered way are as in the original.",
"H-8":"No change; three stairs open to the terrace, the leader's dot stands well inside the gold.",
"I-8":"No change; stairs and walls of the terrace are clean.",
"J-8":"No change; the street wall is one clean line.",
"K-8":"Dynamis - Bastok and its leader are gone, nothing left of them. The court with its stairs and the block in the middle is clean.",
"L-8":"The name is gone. wall-t97461 closes the court all along the east, and nothing stands behind it.",
"G-9":"No change; the leader of South Auction House crosses the walls as in the original.",
"H-9":"Dynamis - Bastok [D] is gone; clear floor and the gate's stairs remain.",
"I-9":"The dot and leader are gone. Stairs on the west, the stables' yard on the east, both clean.",
"J-9":"No change; yard, tower and the building without a name are clean.",
"K-9":"No change; the court's south wall and the cliff line join well.",
"L-9":"No change; the court's corner is closed, wall-40 runs on as in the original.",
"M-9":"No change; only the tapered end of wall-40 at its west edge, else bare paper.",
"H-10":"No change; the gate is closed between the towers. Bastok Mines and South Gate are clear of all lines.",
"I-10":"No change; the wall is closed and the cliff line tapers.",
"J-10":"No change; the wall is closed, the cliff line runs below it."},
"new":[],
"changes":[{"id":"F002","status":"fixed","why":"Both labels and their leaders are gone from the map in H-9, I-9, K-8 and L-8. Bastok Mines is unchanged, and nothing else moved."}]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
s=open('out/report.md').read()
i=s.index("## Routes")
s="""# Review r1 of 295/0, Dynamis - Bastok [D]

The names "Dynamis - Bastok" and "Dynamis - Bastok [D]" are gone with their leaders, so F002 is fixed. Nothing else changed, and there are no new findings.

"""+s[i:]
import re
s=re.sub(r'- Threshold to the spot of .*\n','- Threshold down the steps to the corner in I-9: a plain wall closes it. Without the name it no longer promises a way: cleared up.\n',s)
s=s.replace('The court is a dead end, but the name "Dynamis - Bastok" makes it look like a way on: raised.','Without the name "Dynamis - Bastok" it reads as a dead end, which it is: cleared up.')
s=re.sub(r'- \*\*The two Dynamis names.*\n','- **The two Dynamis names.** They went because the brief lists no way at either spot; nobody has looked in the game. A later run that copies the names of the original again would bring them back.\n',s)
s=s.replace("only the two new names were followed up closely","only the two near the removed names were looked at again in r1")
open('out/report.md','w').write(s)
