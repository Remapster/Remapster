import json
p='out/review-delta.json'
d={"format":"remapster-review-delta/1","summary":"The tunnel is closed all round, every way is open and the passage to map 174/2 fades out. The wall now runs round the rock on the west side of the slope as the remark asks, and the floor has a darker and a lighter shade at its two ends. The slope in G-9 and G-10 still has the two shelf lines that the picture of W-05 shows as wrong.",
"remarks":{"cartographer:slope-rock-shoulder":"followed: wall-t2cf3e runs through all the points of the remark, the floor ends on it, and the way beside it stays open, about 30 px wide"},
"coverage":{
"G-9":"the rock on the west side is walled round as the remark asks; ledge-tbd88e is the line W-05 shows as wrong, raised; the 1.5 yalm step at (876,1105) is low rock at the wall's foot",
"H-9":"south wall and the tip of the inner rock are whole, the way between them is open",
"G-10":"ledge-1 is the second line W-05 shows as wrong, raised with the one in G-9; the lowest chamber is one shade darker, its wall is closed"},
"new":[{"role":"cartographer","cell":"G-9/c4","box":[880,1168,922,1270],"ids":["ledge-tbd88e","ledge-1"],"severity":"medium","category":"design",
"title":"The two shelf lines on the slope are the ones W-05 shows as wrong",
"text":"W-05 names this map and cell (174/15, G-9) for the shelf at the foot of a wall that has no line of its own. Its picture on the sheet walls.png shows this slope twice: right with only the east wall, wrong with two more lines, which have the shape and place of ledge-tbd88e and ledge-1. Both are still on the map. The handoff slope-shelves keeps them because the shelves are wider than 10 px. Measured from line to wall, square to it, that is true in part: ledge-tbd88e is 21 px off at its north end, 12 to 15 px along its middle and under 10 px at its south end; ledge-1 is 10 to 15 px off and under 10 px at its south end. But the picture is of this very place and settles it, and the game map draws neither line. Right: take out ledge-tbd88e and ledge-1, and leave the east wall wall-t3f34b and the floor as they are, so that the slope is plain floor from wall to wall. Only these two lines are meant. If you read the rule otherwise, say so in a handoff for the editor. Also in: G-10."}],
"changes":[]}
json.dump(d,open(p,'w'),indent=1)
