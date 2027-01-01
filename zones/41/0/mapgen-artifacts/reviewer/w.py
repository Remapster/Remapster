import json
d={"format":"remapster-review-delta/1",
"summary":"The map is Qufim Island as the approved original has it, with its three ways out closed by a wall and nothing drawn behind them; the names of the tower and the two teleports, and Jeuno's banner, are gone as they should be. One name that came in from the original is wrong here: Dynamis - Qufim with its leader, which marks the way into this very zone.",
"remarks":{},
"coverage":{
"S1":"the sea's name has the same type, line and place as on the original; clear of walls",
"S2":"wall-17 closes the north-west cave right across at the rocks, the dashed sides end on it, nothing is left behind it",
"S3":"the great wall runs on across the tower gate without a gap, no floor or dashes behind it; the two pillars are as on the original; the vortex name is gone with its exit, rightly",
"S4":"the tower's spires are whole; its name and leader are gone (delkfutts-tower-no-name, N-15)",
"S5":"the name Escha - Zi'Tah is gone with its leader, rightly: the brief lists no such teleport here; walls and floor are as on the original",
"S6":"open sea where the banner stood, no rest of it; an alternate has none (N-16)",
"S7":"open sea fading to paper, no rest of the banner",
"S8":"wall-20 closes the south-east cave right across at the rocks, the sea is closed over the part left out, no arrow or name left",
"S9":"open sea fading to paper, no rest of the banner",
"S10":"bare paper, no rest of the banner",
"whole":"ways, walls, water, chains and islets are as on the original and the game map, and the floor fits the walkable data; no exit arrow is left. The name Dynamis - Qufim at H-7 to J-7 is wrong here, see the finding"},
"new":[{"role":"decorator","cell":"H-7/c2","box":[1034,838,1319,896],"ids":["teleport.dynamis_hieroglyphics:41"],
"severity":"medium","category":"wrong","title":"Dynamis - Qufim is named as a way out on its own map",
"text":"The label teleport.dynamis_hieroglyphics:41, Dynamis - Qufim, stands at I-7 and J-7 with a leader to a dot in the narrow way at (1041, 892). On the original, 126/0, it marks the way into Dynamis (N-02). This map is Dynamis - Qufim itself, as its title says, so the name points a player to a way into the zone they are already in. N-02 names only teleports to another zone, and this map's brief lists none at that spot: its one exit is at (1008, 940) and leads to Qufim Island. The label's note cites the brief's exit at (1035, 892) and a remark dynamis-name; neither is in this map's files. Right is: take this one label out of labels.json with its leader, as was done with the two other teleport names of the original. Outpost and Sea of Shu'Meyo stay. Also in: I-7, J-7."}],
"changes":[]}
json.dump(d,open("out/review-delta.json","w"),indent=1,ensure_ascii=False)
open("out/report.md","w").write("""# Review r0 of map 41/0, Dynamis - Qufim

One finding, medium, for the decorator: the name Dynamis - Qufim with its leader (H-7 to J-7) came in from the original, where it marks the way into Dynamis. Here it names the zone the player is already in, so it has to go.

The rest is right: the three closed ways end at a wall with nothing behind them (E-11), and the names of Delkfutt's Tower, Misareaux Coast and Escha - Zi'Tah and Jeuno's banner are gone without a trace.

## Routes

This map has no zone line, so the walk starts on the snow field at Outpost. I looked at the walked part at zoom 2.

- Outpost to the tower gate, F-6: the great wall is closed there. Nothing suggests a way on.
- Outpost to the north-west cave, by G-5, F-5, E-5: the mouth is open, the dashed sides lead to the wall at D-5. The two side arms end closed.
- Outpost to the pit, by G-7, H-7: open all the way round it.
- The pit to the east field, by H-7, I-7: open, but the dot and leader of Dynamis - Qufim stand in the narrow way and promise an entrance. Raised.
- Outpost to the south shore, by G-7, G-8, H-8: open.
- Outpost to the south-east cave, by H-6, I-7, I-8, J-8, I-9, I-10, I-11: open to the wall at I-11, with a short dashed tunnel at I-8.

## Unsure of

- The brief lists one exit, to Qufim Island, at the pit (1008, 940), set by hand and not exact. N-02 gives a teleport to another zone its name, but a place of arrival none. The data does not say which this is, so I did not ask for the name Qufim Island. An editor may want it.
- Sea of Shu'Meyo stands on one line, where N-14 asks for one word to a line unless the breaks were given. The approved original has it the same way.
- Outpost keeps its name because the original has it (T-03). Its note cites an outpost marker, but this map's brief lists only dynamis_threshold. It is also 2 px from the great wall's buttress, under the 3 px of N-06, as on the original.
- The brief lists a hollow with deep water at F-6 (798, 720), behind the great wall. Neither this map nor the original draws a pond there, and nobody gets there, so I did not raise it.
- Eight drops without a line that the original does not have are 1.5 yalm or less and under 3 yalm long. I judged them as rough ground from the list and did not crop them.
- stops.geojson has no line at all, so it says nothing about unseen walls or one-way drops here.
""")
