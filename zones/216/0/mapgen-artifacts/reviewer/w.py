import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map follows its original and differs only where the game does: four exits and the tunnel in G-7 end at a wall with nothing behind them, and the huts, the lookout, the nation's banner and the old names are gone. Ways, water, hills, trees and names are otherwise those of the original. Nothing new is wrong; the marker position of F001 is still off."
d['coverage'].update({
"S1":"the old exit way ends in a closed tip; its last 6 px are the tunnel stub that the texture still has. No dashes, name or arrow behind",
"S4":"the name Escha - Ru'Aun and its leader are gone; the brief has no such exit here. Walls, bridge and river as on the original",
"S7":"the tunnel, its name and the hut are gone; wall-24 closes the way where the texture's floor ends at y 896. Flat ground where the hut stood",
"S8":"the cove is closed all round and wall-17 follows the foot of the rock in the height map; no exit name or arrow. F001 is a matter of the marker",
"S9":"the way ends in a closed tip just past the mouth, nothing drawn behind it",
"S10":"places 9, 11 and 12: flat ground at the level of the floor round it; only thin low frames remain, too small to draw. Rightly unchanged",
"S11":"the way ends in a closed tip just past the mouth, nothing drawn behind it",
"S12":"the hut is out and its ground is plain floor; the small object and fence of place 10 were never drawn",
"S13":"the lookout and its ladder are out; the texture shows none, and the shore is as on the original",
"whole":"beside the original only the listed changes show. No other way, wall, road, water or building differs in the texture, game map or walkable floor. No exits, so no arrows; Valkurm Dunes is the only name near the maw"})
d['changes']=[{"id":"F001","status":"open","why":"The brief still has the marker at (1440, 874), on or just outside the south wall of the cove, while the height map has the foot of the rock at about y 870. The wall is right. It is for data; no role has to act."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
