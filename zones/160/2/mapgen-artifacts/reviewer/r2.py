import json
d={"format":"remapster-review-delta/1","summary":"The map stays good: walls whole, every way open, ledges and gate right. The red arrow of the south tunnel now has room round its head, and the lantern pillar is one circle as on 160/1. Only the hard-cut north end of the unreached chamber is left, a blemish.",
"remarks":{},"coverage":{
"C-3":"empty paper, unchanged; the cut end of F001 lies on its lower edge",
"C-4":"unchanged: chamber fits, its north end at y 448 is still cut off hard (F001)"},
"new":[],"changes":[
{"id":"F001","status":"open","why":"The end at y 448 is still one hard, straight edge; the cartographer has not run since. It stays a blemish only."},
{"id":"F002","status":"fixed","why":"The wing now stands about 9 px from the hall's west wall and the light border no longer touches it; the tip keeps clear of stone-s1, and the tail stands in the tunnel."},
{"id":"F003","status":"fixed","why":"The lantern pillar is now one circle of radius 7 with paper inside, at its old place; the inner circle is gone, as the finding asked."}]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
