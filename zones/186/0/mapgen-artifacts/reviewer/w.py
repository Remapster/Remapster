import json
c={
"S1":"North gate closed: wall across at y 578, where the walkable floor ends. Tunnel, name and arrow are gone. The game map also has a closed line, about 10 px further south.",
"S2":"Bat's Lair Inn: rooms gone from the data, name and leader gone (N-15), gold shape kept as on the game map. Nothing else to change.",
"S3":"Only rooms and furniture inside gold buildings are gone, so the drawing rightly stays. Alchemists' Guild lost its name with its rooms (N-15); street edges and walkway fit the height map.",
"S4":"West cave closed at about x 470, where the walkable floor ends; tunnel, name and arrow gone. The game map ends the cave further east, but the data counts for position (M-03).",
"S5":"Rooms behind the shop fronts are gone, the walls stand as before. Deegis's Armour and Boytz's Knickknacks lost names and leaders with their rooms (N-15).",
"S6":"Mog Court doors shut: one straight wall, nothing behind it, no name or arrow. The water that is gone lay behind the wall and was never drawn.",
"S7":"South gate closed between its two towers at y 1258, where the walkable floor ends. Way beyond and arrow gone. South Gate names a landmark and stays.",
"S8":"Stable rooms gone from the data, gold shape kept as on the game map. The name Chocobo Stables is gone with its leader (N-15).",
"S9":"The new ground lies along the diagonal street wall, which still fits the height map and the game map. Nothing to draw.",
"whole":"Beside the original only the four closings, their exit labels and five building names differ. No other way, wall, road, water or building differs on the game map or texture. Auction house porch (H-8): the data calls it out of reach, but three open flights of steps lead up in the 3D view and the game map shows them, so it stays floor. Hills at E-8 are gold shapes, as on the game map."}
json.dump({"format":"remapster-review-delta/1","summary":"The map is its approved original with the four gone exits closed and the names of five buildings nobody can enter here removed. Both kinds of change are complete and follow E-11 and N-15. Nothing was found to fix.","remarks":{},"coverage":c,"new":[],"changes":[]},open('out/review-delta.json','w'),indent=1)
