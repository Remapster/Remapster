import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The south room, its way east and gate _77v fit the new data, and the corridor ends at a wall at the foot of the stairs, as the editors' feedback asks. At all 15 listed places and at the south room's gate the channel now runs on beside the walkway. No fault was found; all four passages are open and everything can be reached."
d['remarks']={
"cartographer:channels-run-on-beside-the-ways":"followed: at all 15 places the wall ends 16 px from the middle of the walkway, with a short line across, and the strips are filled. The gate at (1088,1120) is drawn the same way; the data shows the same neck there.",
"cartographer:south-stairs-shut":"followed: wall-22 closes the corridor at x 1248, y 1175 to 1193, and no floor or wall is left east of it.",
"decorator:south-stairs-out":"followed: no stairs, name or arrow at the corridor's end.",
"reviewer:stairs-shut":"followed: the closed end is not raised, and nothing is asked for there."}
d['new']=[]
d['changes']=[{"id":"F001","status":"fixed","why":"The new data has the room: hall 1032,1128 to 1144,1240, platform from 1056,1152, way east y 1176 to 1192 up to x 1248, and floor through the gate at (1088,1120). The drawing fits all of it to about 1 px."}]
json.dump(d,open(p,'w'),indent=1)
