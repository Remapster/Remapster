import json
d={"format":"remapster-review-delta/1",
"summary":"The four ways out of the original are closed at the right spots with nothing drawn behind them, and the five names of buildings nobody can enter are gone. Everything else is as in the approved original. The one finding goes to the editors: the name of the zone the threshold leads to is missing.",
"remarks":{},
"coverage":{
"S1":"Place 16: the floor ends 9 px inside the gate, at the unseen wall (y 579), and wall-t0a9bc closes it from side to side. The tunnel, stairs, name and arrow behind it are gone (E-11).",
"S2":"Place 1: the new ground is a roof eave and door canopy; the street front stays. The gold keeps its shape without the name Bat's Lair Inn (N-15).",
"S3":"Places 2, 4, 10, 12: the new ground is eaves 4 to 7 yalm up over the doors, and only rooms behind the fronts are gone, so no line changes. Walkways and bars are as in the original. The two shop names and their leaders are gone, rightly.",
"S4":"Places 3, 6, 11: two eaves over the walkway and rooms that were never drawn, so nothing to draw. The guild keeps its gold shape and has lost its name.",
"S5":"Place 15: the wall runs on across the mouth at x 472, where the unseen wall stops people, and joins both sides. No tunnel, name or arrow behind it.",
"S6":"Places 5, 9: only rooms inside the gold block are gone. The outline fits the height map and is the original's.",
"S7":"Places 14, 18: one straight wall, wall-t97461, runs across all three doors, which are shut in the 3D view. The short floors, the name and the arrow are gone. The lost water object lies behind the doors, where nothing is drawn.",
"S8":"Place 17: the floor goes 11 px into the gate, to the unseen wall at y 1259, and wall-tbe711 closes it between the two towers. Nothing is drawn behind it.",
"S9":"Places 8, 13: the building is shut in the 3D view, so the name Chocobo Stables is gone, rightly (N-15); this is also the reason for the change at J-9 that the list calls elsewhere. The yard is open to the north. A thin wooden fence still stands in it at x 1203, small and left out as in the original (W-08).",
"S10":"Place 7: the new ground is at street height beside wall-t6ed5e, which fits the edge of the height map. Nothing to draw.",
"whole":"Beside the original only the closed ways and the names differ. Texture and floor data show no other new way, wall, road, water or building. No exit arrow is left over. The kept names (Ore Street, Depot, South Gate, South Auction House) are clear; their places and the leader are the original's. The drops listed without a line are crates, barrels, decks and small spots, as in the original. The large ground out of reach at E-8 is the two gold buildings; the terrace at H-8 has open stairs in the 3D view. Raised: the name at the threshold, H-10."},
"new":[{"role":"data","cell":"H-10/a1","box":[975,1216,1000,1240],"ids":[],"severity":"low","category":"missing",
"title":"The threshold to Bastok Mines has no name",
"text":"The brief's table of exits has one way out, to Bastok Mines (234) at (991, 1224), set by hand and not exact, beside the marker dynamis_threshold at (983, 1232). The finished map has no name there, so a player sees no way out at all. N-02 asks for the zone's name beside a teleport to another zone, small and pale, in the type door, and names that table as the source. exits.json is empty and labels.json has no teleport label, so none was made. Right would be \"Bastok Mines\" in the type door beside the marker, with no arrow and no opening in the wall. If the editors do not count a threshold as a teleport, the map is right as it is."}],
"changes":[]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 295/0, Dynamis - Bastok [D]

The map is its approved original with four ways closed and five names taken out. Both are right. One low finding, for the editors.

## Routes

- Threshold (H-10) to the closed South Gate (H-10): the wall between the towers reads as shut. Raised: no name says that the threshold leads to Bastok Mines.
- Threshold to South Auction House (H-9, H-8): three open stairs up to the terrace. The data calls it out of reach; heights and the 3D view show plain stairs.
- Threshold to the yard of the former stables (H-9, I-9, J-9): open to the north, the building shut and without a name.
- Threshold to the east court (I-8, J-8, K-8): stairs down on both sides, then a wall all along the east side. Reads as a dead end, which it is.
- Threshold to Ore Street (H-7, H-6, I-6, J-6, K-6): walkways, bars and sunken street as in the original; the way ends at the gold block.
- Square to the north gate (G-6, F-6, F-5): the wall across the gate reads as shut.
- Square past the Depot to the west yard (G-7, F-7, E-7, D-7): the ramp up is open, and the wall at its west end reads as shut.

## Unsure

- **Stairs of South Auction House (H-8).** Nobody has tried them in the game. If something invisible shuts them, they need a line, and the name may have to go.
- **Name at the threshold.** N-02 speaks of teleports; whether a Dynamis threshold counts as one is for the editors.
- **Water round the Depot (G-7).** The data has some in the channel, the original draws none, and the table lists no change there. Not raised; if it is wanted, it belongs on both maps.
""")
