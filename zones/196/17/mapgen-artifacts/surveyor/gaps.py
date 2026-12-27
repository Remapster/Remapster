import json
p='out/handoff.json'; h=json.load(open(p))
h.append({"id":"outer-wall-gaps","for":["cartographer","reviewer"],"text":"The outer wall of the large cavern is closed rock all round, except at the tunnel mouth in the south. The wall lines have gaps in the east (x 264 to 266, y 222 to 232 in map units) and at the northwest corner (x 232 to 236, y 216 to 221), and run a little inside the edge in the north. Close them along the edge of the trimmed picture.","applies_to":{"box":[229,213,267,250]}})
json.dump(h,open(p,'w'),indent=1)
p='out/report.md'; s=open(p).read()
s=s.replace("- Two rock pillars and most","- The large cavern's outer wall line still has gaps in the east and at the northwest corner (`outer-wall-gaps` in the handoff).\n- Two rock pillars and most")
s=s.replace("The outer wall of both caverns is nearly closed","The outer wall has fewer gaps")
open(p,'w').write(s)
