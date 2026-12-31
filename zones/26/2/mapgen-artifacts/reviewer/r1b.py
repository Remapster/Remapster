import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']['G-11']="Unchanged: door _0q7 open, stub closed at its back."
d['coverage']['H-9']="West pit brown up to its line, ramp to 26/3 light and open at the ring, but its far end meets the brown in a hard edge; bridge edge uneven on the pit side."
d['coverage']['I-9']="East pit brown, stairs to 26/1 open at the arch, but their far end meets the brown in a hard edge; F004's ink still there; the leader reads well on the brown."
d['summary']="The shaft round Breakaway Bridge is two brown pits now, as the ticket asks, with the bridge, the ramp and the stairs light and both ways open at the ring. The far ends of the two ways stop hard against the brown instead of fading, which is for compose; small blemishes are left at the bridge's edge and at those ends. Whether the shaft is a pit or a hole is a question for the editor."
d['new']=[
{"role":"compose","cell":"I-9/b2","box":[1046,1086,1163,1152],"ids":["floor-23","floor-30","wall-41","wall-42"],
"severity":"medium","category":"readability","title":"The ways to 26/3 and 26/1 end hard against the brown pit",
"text":"The floor of both ways fades to the paper's colour at its far end, but the brown of the pit begins there at once with a sharp edge: floor-23 from (1051, 1089) to (1066, 1105), floor-30 from (1138, 1150) to (1161, 1143). At zoom 2 the ramp and the stairs look like light platforms that end over the shaft, so a player would not think that they lead on to another map. In the game both go on along the shaft's wall (mg view of the whole zone from (1088, 1150), height 60). Right: the end of a way past a passage fades out (E-02) also where a pit lies beside it, for example with the brown coming in softly over the last stretch of the way, and no sharp edge across it. Along the sides of the ways and everywhere else the brown stays full up to its line. Also in: H-9."},
{"role":"cartographer","cell":"H-9/d2","box":[1074,1102,1102,1202],"ids":["wall-41","wall-42","wall-33","wall-34"],
"severity":"low","category":"design","title":"The bridge's edges are uneven on the pit side",
"text":"wall-41 and wall-42 are natural lines and run 1 px beside the bridge's built edges wall-33 and wall-34. compose shifts them to and fro, so each edge of the plank bridge swells from 3 to about 4.5 px and back, at zoom 8 clearly, at zoom 2 as a slightly heavy line. Beside planks a line is built and straight (W-01). Right: the bridge's edge is one straight line of 3 px on both sides, with the brown up to it. One way to try: run the pit's outline there about 1 px inside the bridge's edge line, towards the planks, so far that its shifts stay under wall-33 and wall-34 and nothing shows on the bridge's floor. If that shows on the floor or leaves a gap in the brown, leave it as it is. Also in: I-9."}]
d['changes']=[
{"id":"F005","status":"fixed","why":"Both sides of the shaft are closed outlines with data-pit and are brown up to their lines; bridge, ramp and stairs are light, and both ways are open at the ring. It is no duplicate of F003: that one was the closed arch to 26/1, which is still open, and this one is the fill of the shaft. One correction to my text: the rails are along the bridge and the planks only. mg view from (1050, 1190), yaw 0, shows bare rock with no rail on the ramp's open side, and stops.geojson does not cover the floor of map 26/3, so it does not prove that nobody can drop there. Pit or hole is therefore open, and the cartographer's question to the editor (bridge-pit-or-hole) is right; until it is answered the pit stays."},
{"id":"F004","status":"open","why":"Still there in another shape: the line of wall-42 turns at (1138, 1150) and runs on faintly for about 12 px along the open end of floor-30. A dark ragged speck of about 2 px also stands where each way's end meets the ring, at (1159, 1142) and (1052, 1090). compose makes them; low."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
s=open('out/report.md').read()
a=s.index('## Routes'); 
head='''# Review r1 of map 26/2, Tavnazian Safehold, regeneration ticket

The 13 cells asked for were looked at. F005 is fixed: the shaft on both sides of Breakaway Bridge is a brown pit. Two new findings: the far ends of the ways to 26/3 and 26/1 stop hard against the brown (compose, medium), and the bridge's edges are uneven on the pit side (cartographer, low). F004 (compose, low) stays open.

## The ticket

- **W-12, pit:** on the map, wall-41 and wall-42. Pit or hole is a question for the editor, see below.
- **N-02, names of teleports and Elevators to another zone:** nothing to name. The brief has no such way; the four roads are named.
- **The changes on master:** floor-18, floor-19, floor-20 and floor-21 are still in the drawing.

'''
s=head+s[a:]
s=s.replace("The shaft beside the bridge reads as solid rock: raised.","The shaft beside the bridge reads as a pit now.")
s=s.replace("both open at the ring. The hook of F004 is at the end of the stairs.","both open at the ring. Their far ends look like platforms over the shaft: raised for compose.")
i=s.index('## Unsure of'); j=s.index('- **West tunnel'); 
s=s[:i]+'''## Unsure of

- **Pit or hole.** The floor of map 26/3 lies under the shaft. In r0 I said that rope rails keep people out. That holds for the bridge and the planks; the ramp's open side is bare rock without a rail, and stops.geojson does not cover the floor of 26/3. If people can drop from the ramp, W-11 asks for a hole. Somebody has to try it in the game, at about (1050, 1174) and (1123, 1190).
- **Map 26/3 and map 26/1.** Whether they show the same shaft in the same way was not checked, as their drawings are not in this folder.
'''+s[j:]
s=s.replace("crosses three lines, as the game map's does.","crosses three lines, as the game map's does. It reads well on the brown. The tool also says it runs along wall-42; the picture shows only two slanted crossings.")
open('out/report.md','w').write(s)
