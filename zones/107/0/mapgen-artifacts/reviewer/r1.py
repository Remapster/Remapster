import json
d={"format":"remapster-review-delta/1","summary":"South Gustaberg reads clearly and is ready for the editors: ways, terraces, pits, coast and exits fit the data and the game map. The four findings of the last review are fixed: the lighthouse tower stands clear of the coast, its chamber is open only at the arch, with steps, and the ledge at Vomp Hill tapers.",
"remarks":{},"coverage":{
"L-9":"unchanged: coast, sea rock and road right",
"L-10":"chamber wall closed on the west, open only at the arch, two faint steps in it; road and coast unchanged",
"M-10":"slim tower whole and clear of the coast, east wall of the chamber plain beside it; the short piece of wall-11 west of the tower meets it cleanly"},
"new":[],"changes":[
{"id":"F001","status":"fixed","why":"the gallery keeps clear floor to the coast, and the chamber's east wall is a line of its own with floor between it and the tower; they meet only at the foot, which reads well"},
{"id":"F002","status":"fixed","why":"the west wall runs up to (1585, 1262) and the opening is as wide as the arch in the texture, with the laid floor along that edge"},
{"id":"F003","status":"fixed","why":"two thin, faint lines lie across the climb in the arch"},
{"id":"F004","status":"fixed","why":"the end bends softly and runs out to a point, and the gap of the ramp is as wide as before"}]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
