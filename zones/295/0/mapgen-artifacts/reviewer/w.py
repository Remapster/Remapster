import json
d={"format":"remapster-review-delta/1",
"summary":"The four ways out of the original are closed at the right spots, and the names of buildings nobody can enter are gone. New since the last review are two names that came over from the original, Dynamis - Bastok and Dynamis - Bastok [D]. They name ways into Dynamis that lie in Bastok Mines and not in this zone, so they have to go. Nothing else is to be changed.",
"remarks":{},
"coverage":{
"S1":"Place 16: the floor ends a few px inside the gate, where the unseen wall is, and wall-t0a9bc closes it from side to side. Nothing is drawn behind it (E-11).",
"S2":"Places 4, 11, 12: the sheet shows a roof eave about 6 yalm up and bits of floor behind the doors, nothing to draw. The gold keeps its shape without the name Bat's Lair Inn (N-15).",
"S3":"Places 1, 5, 6, 9: eaves over the walkway and rooms inside the gold, nothing to draw. Walkways and sunken street fit the height map; the Alchemists' Guild has no name, rightly.",
"S4":"Place 15: the wall runs on across the mouth and joins both sides. No tunnel, name or arrow behind it.",
"S5":"Places 2, 3, 10: an eave and bits of floor behind doors, nothing to draw. Walkways and bars are as in the original; the two shop names are gone, rightly.",
"S6":"Places 14, 18: wall-t97461 runs across all three doors, and the floors behind, the name and the arrow are gone. But the leader of Dynamis - Bastok starts in this court, where no such way exists: see the finding.",
"S7":"Place 17: wall-tbe711 closes the gate a few px in, nothing behind it. Bastok Mines stands beside the threshold in the type door, as ticket-2026-12-31 asks.",
"S8":"Places 8, 13: the building is shut, so Chocobo Stables has no name (N-15), the reason for the change at J-9. Yard and gold shape are as in the original.",
"S9":"Place 7: the new ground is at street height up to wall-t6ed5e, which fits the edge of the height map. Nothing to draw.",
"whole":"Beside the original only the closed ways and the names differ; texture, floor data and stops show no other new way, wall, road, water or building. No exit arrow is left over. Two names are wrong here: Dynamis - Bastok (K-8, L-8) and Dynamis - Bastok [D] (H-9, I-9), see the finding. changes.md cannot list them, as the original has them too. The drops without a line are settled by the handoff crates. Ground out of reach: E-8 is two gold buildings; the terrace at H-8 stays open, as its stairs are plain in the texture (handoff auction-stairs)."},
"new":[{"role":"decorator","cell":"I-9/a4","box":[1037,1094,1147,1212],"ids":["door.dynamis_d","door.dynamis"],
"severity":"medium","category":"wrong","title":"Two names of ways into Dynamis that are not in this zone",
"text":"The labels door.dynamis_d, \"Dynamis - Bastok [D]\" with its dot at (1124, 1208), and door.dynamis, \"Dynamis - Bastok\" with its dot at (1415, 1042), came over from the original 234/0. There they name the ways from Bastok Mines into Dynamis (N-02). This map is Dynamis - Bastok [D] itself: one label names the zone the player is already in, the other promises a way to another zone. The brief's table of exits has one way only, to Bastok Mines at (991, 1224), and its markers have only dynamis_threshold there; nothing is listed at the two dots. Their notes cite the brief's table of exits, but this map's table has neither. A player would look for two ways out that do not exist. Right: take both labels out of labels.json with their leaders, as the game differs here, and keep teleport.bastok-mines as it is. Also in: H-9, K-8, L-8."}],
"changes":[]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
s=open('out/report.md').read()
a,b=s.split("## Routes",1)
a="""# Review r0 of 295/0, Dynamis - Bastok [D]

The map is its approved original with four ways closed and five names taken out. One new finding, medium, for the decorator: the names "Dynamis - Bastok" (K-8, L-8) and "Dynamis - Bastok [D]" (H-9, I-9) came over from the original with its last change. They name the ways from Bastok Mines into Dynamis, which this zone does not have.

"""
b=b.replace("- Threshold to the yard","- Threshold to the spot of \"Dynamis - Bastok [D]\" (I-9): down the steps to a corner with a plain wall. The name promises a way that is not there: raised.\n- Threshold to the yard",1)
b=b.replace("Reads as a dead end, which it is.","The court is a dead end, but the name \"Dynamis - Bastok\" makes it look like a way on: raised.")
b=b.replace("## Unsure\n","## Unsure\n\n- **The two Dynamis names.** The ticket says that what the original changed stays, except where the game differs here. I take these as such a place, because the brief lists no way at either spot. The 3D view at I-9 shows only paving and wall; the one at K-8 was too close to a wall to show the spot.\n- **How this was walked.** The route lines are from the last review, checked against two pictures at zoom 2; only the two new names were followed up closely.",1)
open('out/report.md','w').write(a+"## Routes"+b)
