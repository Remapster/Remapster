import json
d={"format":"remapster-review-delta/1",
"summary":"The map is its approved original with the four ways out closed and five names of shut buildings taken out, all at the right spots. The name Bastok Mines now stands beside the threshold in H-10, small and pale, as the ticket asks. No new findings.",
"remarks":{"decorator:ticket-2026-12-31":"followed: Bastok Mines stands in the type door beside the threshold at (991, 1224), as N-02 asks, with no arrow and the wall left shut. It ends 28 px west of the threshold, outside the wall, because the floor between wall, stairs, gate and grid line is too small for it."},
"coverage":{
"S1":"Place 16: the floor ends a few px inside the gate, at the unseen wall, and wall-t0a9bc closes it from side to side. Nothing is drawn behind it (E-11).",
"S2":"Places 4, 11, 12: the new ground is a roof eave and door canopies, so no line changes. The gold keeps its shape without the name Bat's Lair Inn (N-15).",
"S3":"Places 1, 5, 6, 9: two eaves about 6 yalm up and rooms inside the gold blocks, nothing to draw. The Alchemists' Guild has lost its name, rightly.",
"S4":"Place 15: the wall runs on across the mouth, where the unseen wall stops people, and joins both sides. No tunnel, name or arrow behind it.",
"S5":"Places 2, 3, 10: an eave over the walkway and rooms that were never drawn. Walkways and bars are as in the original; the two shop names and their leaders are gone, rightly.",
"S6":"Places 14, 18: one straight wall, wall-t97461, runs across all three doors. The short floors, name and arrow are gone, and the lost water lies behind the doors.",
"S7":"Place 17: the floor goes on a few px into the gate and wall-tbe711 closes it between the towers; nothing behind it. New: Bastok Mines beside the threshold, in the type door, 5 px clear of wall-38 and under the grid line. That is the change at H-10 the list calls elsewhere; the ticket asks for it.",
"S8":"Places 8, 13: the building is shut, so Chocobo Stables has no name (N-15), which is the reason for the change at J-9. The gold shape and the yard are as in the original.",
"S9":"Place 7: the new ground is at street height beside wall-t6ed5e, which fits the edge of the height map. Nothing to draw.",
"whole":"Beside the original only the closed ways and the names differ. Texture and floor data show no other new way, wall, road, water or building. No exit arrow is left over, and there is no exit that needs one. All five labels are clear; the leader of South Auction House is the original's. The drops listed without a line are crates, decks and small spots that the cartographer's handoff explains, away from the listed places. The ground out of reach at E-8 is two gold buildings; the terrace at H-8 has plain stairs in the texture and heights and stays open, as in the original."},
"new":[],"changes":[{"id":"F001","status":"fixed","why":"Bastok Mines stands beside the threshold in H-10, in the type door, with no arrow and no opening in the wall."}]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 295/0, Dynamis - Bastok [D]

The map is its approved original with four ways closed and five names taken out. New in this run: "Bastok Mines" stands beside the threshold in H-10, small and pale, as the ticket asks, so F001 is fixed. No new findings.

## Routes

- Threshold (H-10) to the closed South Gate (H-10): the wall between the towers reads as shut. The name Bastok Mines now says where the threshold leads.
- Threshold to South Auction House (H-9, H-8): three open stairs up to the terrace. The data calls it out of reach; heights and texture show plain stairs.
- Threshold to the yard of the former stables (H-9, I-9, J-9): open to the north, the building shut and without a name.
- Threshold to the east court (I-8, J-8, K-8): stairs down on both sides, then a wall all along the east side. Reads as a dead end, which it is.
- Threshold to Ore Street (H-7, H-6, I-6, J-6, K-6): walkways, bars and sunken street as in the original; the way ends at the gold block.
- Square to the north gate (G-6, F-6, F-5): the wall across the gate reads as shut.
- Square past the Depot to the west yard (G-7, F-7, E-7, D-7): the ramp up is open, and the wall at its west end reads as shut.

## Unsure

- **Place of the name (G-10, H-10).** It stands outside the wall, as the floor has no room for it. Without the threshold's marker, which is not part of the drawing, it could be taken for the name of the land there. It is within the distance that needs no leader (N-10), so this is not raised. The threshold's position is set by hand and not exact.
- **Stairs of South Auction House (H-8).** Nobody has tried them in the game. If something invisible shuts them, they need a line, and the name may have to go.
- **Water round the Depot (G-7, G-8).** The data has some in the channel, the original draws none, and the table lists no change there. Not raised; if it is wanted, it belongs on both maps.
""")
