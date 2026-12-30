import json
p="out/review-delta.json"; d=json.load(open(p)); c=d["coverage"]
c.update({
"S7":"Guild and sundries rooms, names and leaders gone, walls closed. The stairwell stays; the landing's edge meets wall-46, and the small corner south-west of it is the lower hall, as the heights show.",
"S8":"Grocery and the house at F-9 gone with the grocery's name; the walls run through and the stairs up to the north walkway stay.",
"S9":"wall-53 closes the north way over its full width, where the data stops people at y 934. Passage, dashes, name and arrow behind it are gone. The raised ground on both sides is as in the original.",
"S10":"Both shops gone with names and leaders; one unbroken wall behind the walkway. The new ground at K-7 is a strip at the house front, too small to draw.",
"S11":"House room gone; wall-5 runs through to the walkway's end and on.",
"S12":"Two house rooms gone; the wall behind the walkway is closed and the stairs up to it stay.",
"S13":"wall-47 closes Westgate between the two piers, where the data has its unseen wall. Tunnel, dashes, name and arrow are gone.",
"S14":"wall-50 closes Eastgate, a mirror of Westgate; nothing is left behind it.",
"S15":"Stables' name and leader gone (N-15); the gold shape and the outline behind it stay as on the game map. The new ground is inside the gold or a tiny niche.",
"whole":"Beside the original only the rooms, their names, the four exits and what lay behind them are gone. Game map, street texture and walkable floor show no other change. The flagged label spacing, loose ends and the auction house's leader are the original's too."})
d["summary"]="The map follows its original, and what the event changes is drawn: all four closed ways end at a wall with nothing behind, the 16 house rooms are gone and the buildings nobody can enter have no name. No findings."
json.dump(d,open(p,"w"),indent=1)
open("out/report.md","w").write("""# Review r0, 185/0 Dynamis - San d'Oria

All 15 spots and the whole map beside its original were looked at. The four closed ways end at a wall where the data stops people, nothing is drawn behind them, and no building that lost its rooms has a name. No findings.

## Routes

The map has no exit, so the routes start at the closed ways and the named places.

- Westgate to Victory Square, by F-9, G-9, H-9: the way is under the arches of the wall passage, whose dashed edges are drawn as in the original. Cleared up with the heights and the walkable floor.
- Eastgate to Victory Square, by L-9, K-9, J-9: the same, mirrored.
- Closed north gate to the South Auction House and the stables, by I-8, I-9, H-10, I-11: the wall across the gate reads as closed. Nothing raised.
- Victory Square to the manor's forecourt, by Pikeman's Way, E-8, D-7, C-6: every shop front reads as a closed wall. The porch ends at the shut door.
- Pikeman's Way to Watchdog Alley and the garden at E-7, by G-7, F-6, F-7: nothing raised.
- Victory Square to the closed Residential street, by Cavalry Way, K-8, L-6, M-5: the street ends at a wall. Nothing raised.
- Lion Square to Squire Alley, by M-7, M-8, L-8: the stairs to the east walkway are clear. Nothing raised.

## Unsure of

- **Walkways without a way up** (handoffs walkways-without-stairs and walkways-cut-off): at D-7, E-8 south, F-6 to G-7, K-7 west and the tavern's balcony the only way up seems to have been through rooms that are gone here. `reachable.geojson` counts them as reached on foot, but it can be wrong where floor data runs across a ledge. In 3D pictures at K-7 and E-8 I saw no stair up; I did not trace every walkway. They hang over the open street and not behind a closing, and the original draws the walkway on the east side of K-7, which has no stair or door there either, with full lines. So I raised nothing. An editor may want them paler (F-03).
- **South Auction House** keeps its name. It has no door or room on the original either, so I read N-15 as not touching it.
- **The small closed corner at D-8**, round (546, 1027), is right by the heights, but a player may wonder what it is.
- **Drops**: three are listed that the original does not have on its list, all of 1.8 yalm or less: two at the front of the gold stables, one at a door step at E-8. By place and height I took them for steps and did not crop each one.
- **Labels**: Victory Square stands 1.2 px from the stair walls, and the auction house's leader crosses two lines. The original has both.
""")
