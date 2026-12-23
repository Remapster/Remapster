import json
p='out/review-delta.json'; d=json.load(open(p))
d["new"]=[f for f in d["new"] if "leader runs close" not in f["title"]]
for f in d["new"]:
    if "Rusty Anchor" in f["title"]:
        f["title"]="The pub and the cargo rooms lack the ink outline of the game's map"
        f["ids"]=["floor-14","floor-16","floor-17"]
        f["text"]=("The game's map draws the Rusty Anchor Pub as a square in the same ink line as Regine's Magicmart and the agency, and the walls of Cargo Rooms A and B in ink where they lie south of the gallery (y 1178 and on). Here only the thin room outlines floor-14, floor-16 and floor-17 stand on plain paper, much weaker than the two shops that have the landmark outlines magicmart and agency-outline. "
        "Right would be landmark outlines with rm-s-building and no gold fill: along floor-14, open at door _6g0 (907, 943 to 951), and along the cargo rooms' side walls and south ends below the gallery, open at doors _6g3 and _6g4. Under the gallery the thin lines are fine. Also in: G-8, H-9, H-10, I-9, I-10.")
d["coverage"]["H-8"]="small jetty closed and right; the Cargo Room A leader passes 4 px under the dock wall for 13 px, close but within the rule"
d["coverage"]["J-5"]="east wall straight; Airship Docks stands beside it, clear of all lines, and still reads as the dock's name"
d["coverage"].update({
"H-10":"square, both cargo doors and the terrace front right, its free ends are the stairs; the south wall hides under the grid line at y 1344",
"I-10":"east side of the square and the terrace mirror the west; same south wall under the grid line",
"H-11":"empty but for the auction house leader, which ends on the terrace",
"I-11":"empty paper, right; the wall at its top edge lies under the grid line"})
d["new"].append({"agent":"cartographer","cell":"H-10/b4","box":[960,1340,1178,1348],"ids":["wall-t6282b","wall-tbe520","wall-tddd2b","floor-10","wall-t7b14d","floor-1"],"severity":"low","category":"readability","title":"The auction square's south wall lies exactly under a grid line",
"text":"The level runs of wall-t6282b (x 962 to 1030) and wall-tbe520 (x 1107 to 1176) are at y 1344, where the grid has a line, and the grid is drawn over the walls: only a thin dark fringe is left, and the square seems to have no south wall there. Right would be these runs 3 or 4 px off the grid line, with the ends of wall-tddd2b and the edge of floor-10 moved with them so that all still meet. Also in: I-10, and H-3, where the south side of the landing stage (wall-t7b14d and floor-1, x 976 to 1039) is at y 448 on a grid line in the same way."})
d["summary"]="A clear and faithful map of Port San d'Oria: every place can be reached, all 11 doors and both exits are open, and floors, levels, water and names agree with the data and the game's map. Three low blemishes are left: the blocked strip north of the agency is not marked, the pub and the cargo rooms are drawn weaker than on the game's map, and two walls hide under grid lines."
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
