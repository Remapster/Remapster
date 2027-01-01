import json
c={
"S1":"North gate closed: wall across at y 578, where the walkable floor ends. Tunnel, name and arrow are gone.",
"S2":"Bat's Lair Inn: rooms gone from the data, name and leader gone (N-15), gold shape kept as on the game map. Nothing else to change.",
"S3":"Only rooms and furniture inside gold buildings are gone, so the drawing rightly stays. Alchemists' Guild lost its name (N-15); street edges and walkway fit the height map.",
"S4":"West cave closed at about x 470, where the walkable floor ends; tunnel, name and arrow gone.",
"S5":"Rooms behind the shop fronts are gone, the walls stand as before. Deegis's Armour and Boytz's Knickknacks lost names and leaders (N-15).",
"S6":"Mog Court doors shut: one straight wall, no floor behind it, no Residential Area name or arrow. But the leader and name door.dynamis, copied from the original, name this map itself: raised. The way out to Bastok Mines has no name: raised.",
"S7":"South gate closed between its two towers at y 1258, where the walkable floor ends. Way beyond and arrow gone. South Gate names a landmark and stays. door.dynamis_d just north-east of it is raised.",
"S8":"Stable rooms gone from the data, gold shape kept as on the game map, name and leader gone (N-15). The label door.dynamis_d west of it is raised.",
"S9":"The new ground lies along the diagonal street wall, which still fits the height map and the game map. Nothing to draw.",
"whole":"Beside the original the four closings, their exit labels and five building names differ, all rightly. Two names that should differ do not: Dynamis - Bastok (K-8, L-8) and Dynamis - Bastok [D] (H-9, I-9) are ways in from Bastok Mines and do not belong here; raised. No other way, wall, road, water or building differs on the game map, texture or walkable floor. Auction house porch (H-8): called out of reach, but open steps lead up on the texture and the game map, so it stays floor. The ground out of reach at E-8 is under gold shapes, as on the game map."}
new=[
{"role":"decorator","cell":"L-8/a2","box":[1409,1003,1680,1048],"ids":["door.dynamis","door.dynamis_d"],"severity":"medium","category":"wrong",
"title":"Two labels name ways into Dynamis on the Dynamis map itself",
"text":"door.dynamis (\"Dynamis - Bastok\", dot at 1415,1042, name in L-8 and M-8) and door.dynamis_d (\"Dynamis - Bastok [D]\", dot at 1124,1208, name at 1037,1094 to 1147,1149) came with the original, 234/0. There they mark the ways from Bastok Mines into Dynamis (N-02). This map is Dynamis - Bastok, as its title says, so the first name points to the map the player is already on, and both promise a way that is not here: the brief's table of exits for this map has one row only, to Bastok Mines (234), and none to either of these names. The game differs here, so they do not stay. Right: both labels out of labels.json, each with its leader and dot. Nothing else in the drawing changes for it. Also in: K-8, H-9, I-9."},
{"role":"decorator","cell":"K-8/d2","box":[1409,1003,1680,1048],"ids":[],"severity":"medium","category":"missing",
"title":"The way out to Bastok Mines has no name",
"text":"The brief's table of exits has one row: Bastok Mines (234) at 1465,1011, set by hand and not exact, with the marker dynamis_threshold at the same spot in the Mog Court. N-02 gives such a way to another zone that zone's name, small and pale, type door, and says that the table has the places. The map has no such name, so a player sees no way out at all. Right: the label \"Bastok Mines\", type door, no exit arrow, as it is no way through the shut east wall. The court has little room, so the name can stand east of it, where door.dynamis stands now, with a leader whose dot lies on the court's floor near the marker, clear of the walls (N-11). If you know this spot to be a place of arrival only, N-02 wants no name: then refuse this with the reason."}]
json.dump({"format":"remapster-review-delta/1","summary":"The four gone exits are closed and five buildings nobody can enter here have lost their names, all rightly. The update of the original brought two labels for the ways into Dynamis, which are wrong on the Dynamis map itself. The one way out, to Bastok Mines, has no name.","remarks":{},"coverage":c,"new":new,"changes":[]},open('out/review-delta.json','w'),indent=1)
p='out/report.md'; s=open(p).read()
a=s.index('No findings.'); b=s.index('## Routes')
s=s[:a]+"""Two findings, both for the decorator.

- "Dynamis - Bastok" (K-8, L-8) and "Dynamis - Bastok [D]" (H-9, I-9) came over from Bastok Mines, where they mark the ways into Dynamis. This map is Dynamis - Bastok, so they name ways that are not here.
- The one exit in the brief's table, to Bastok Mines (Mog Court, K-8), has no name (N-02).

The rest is right: the four gone exits are closed, and five buildings nobody can enter here have lost their names (N-15).

"""+s[b:]
s=s.replace("K-8), by J-8: clear. The east wall reads as closed.","K-8), by J-8: the way is clear and the east wall reads as closed. Raised: the name there is this map's own, and the way out to Bastok Mines has none.")
s=s.replace("H-9: clear. The gate reads as closed between its towers.","H-9: the way is clear and the gate reads as closed between its towers. Raised: Dynamis - Bastok [D] beside the steps.")
s=s.replace("## Unsure of, for the editors\n","## Unsure of, for the editors\n\n- **Bastok Mines (K-8).** The table lists the spot as an exit, but it was set by hand and is \"not exact\". If people only arrive there, N-02 wants no name.",1)
open(p,'w').write(s)
