import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({
"S25":"the island's arrow goes on from its covered way, crosses the shore once and points west-south-west, with the number 3 beside it; clean",
"S26":"the bridge fades out at its open end and the arrow to Rolanberry Fields [S] goes on from it; clean",
"whole":"beside the original only the changes of this zone show: fort walls with eleven shut gates, closed east shore, no Artisan Bridge. The exit arrows point from their ways to their names. No road, wall, water or building of this zone is missing against the texture, the game map and the walkable floor"})
d['summary']="The eleven gates of the fort walls now show as shut: two thin lines from wall end to wall end at each, as rule R-03 asks, and mg view shows a closed grille or double door at every one. Nothing else differs from the last review. Nothing new is raised; only the square wall ends (F003, low, for compose) stay open."
d['remarks']={"decorator:ticket-2026-12-31":"followed: all eleven gates _2c0 to _2ca have the two thin lines, plain, 2.5 px apart, straight across from wall to wall, with walls and floor going on. Looked at each from both sides in mg view: grilles at _2c3 to _2c7, double doors at the others, all shut across an open way. The doors _2cb to _2ch have no mark"}
d['changes']=[{"id":"F003","status":"open","why":"looked again, nothing changed: wall-104, wall-105, wall-106, the right end of wall-108, the lower end of wall-130 and the left end of wall-131 are still cut off square. Whether an end beside a ramp counts as an opening (W-10) is for the editors"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
