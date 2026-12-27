import json
d={"format":"remapster-review-delta/1",
"summary":"Both eastern caves now have their arrow and name, clear of each other and of the walls, so every exit is marked. Nothing else changed. Only low blemishes are left: four for compose and one for the cartographer.",
"remarks":{},
"coverage":{
"E-6":"unchanged; pale strip in the cave still there (F003), rest right",
"I-6":"unchanged, clean but for the arrow's pale border (F002)",
"J-6":"unchanged; the drop line still pales under the arrow (F002)",
"K-6":"unchanged, clean",
"E-7":"unchanged; walls and drop still pale under the arrow (F002)",
"I-7":"unchanged; the faint patch by the door is still there (F004)",
"J-7":"the cave now has its own arrow, from its open end and clear of the other cave; pale strip still there (F003)",
"K-7":"the arrow now turns east from the cave's end and keeps clear of the other; pale strip still there (F003)",
"G-8":"unchanged; wall and shore as before (F005)",
"I-8":"unchanged, clean",
"J-8":"the new name Den of Rancor stands clear of the corridor wall and of the grid lines",
"I-9":"unchanged, clean",
"J-9":"unchanged, clean",
"E-10":"unchanged; pale strip in the cave still there (F003)"},
"new":[{"role":"compose","cell":"K-8/a2","box":[1308,985,1780,1077],"ids":["exit.zone_line:z4fg","exit.zone_line:z4fc"],"severity":"low","category":"design","title":"Den of Rancor stands twice for two exits 93 px apart",
"text":"The two eastern caves each have a label Den of Rancor, side by side, while E-05 asks for one shared name for exits to the same zone within 160 px. The decorator had no other way, as a label holds one arrow only, and the map reads well as it is. Right: a label that can hold two arrows; then exit.zone_line:z4fg can go and exit.zone_line:z4fc gets an arrow from each cave. Until then the two names are the better choice: do not take one away."}],
"changes":[
{"id":"F001","status":"fixed","why":"The cave end at J-7 now has an arrow and a name, exit.zone_line:z4fg. That the name stands twice is a finding of its own, for compose."},
{"id":"F002","status":"open","why":"Looked at E-7 and J-6 again: the ledges and the side walls are still pale under the arrows' light border."},
{"id":"F003","status":"open","why":"The pale strip along the inner cave wall is still there in E-6, J-7, K-7 and E-10."},
{"id":"F004","status":"open","why":"The faint oval west of the door _mfb is still there, seen at zoom 10."},
{"id":"F005","status":"open","why":"The cartographer has not run since; wall-t61e1f and the shore are the same."},
{"id":"F006","status":"fixed","why":"Each cave has an arrow from its own open end to a name of its own. The arrows part, cross no wall and do not point at the other cave, so the two no longer read as one way. The second name is accepted here, as the finding itself allowed it."}]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
s=open('out/report.md').read()
i=s.index('- **Exit z4fg'); j=s.index('- **Upper west')
s="""# Review of 159/2, Temple of Uggalepih, second look at r0

The missing arrow is there now: F001 and F006 are fixed. The other 21 cells did not change and were not looked at again. Only low findings are open: F002, F003, F004 and a new one for compose, F005 for the cartographer.

What I am unsure of:

- **Den of Rancor twice.** E-05 asks for one name for both eastern caves, but a label holds one arrow only. Two names read well, so I raised it as low, for compose. The editors may simply accept it.
"""+s[j:]
open('out/report.md','w').write(s)
