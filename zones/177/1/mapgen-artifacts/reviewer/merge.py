import json
p='out/review-delta.json'
d=json.load(open(p))
d["new"]=[f for f in d["new"] if "square stub" not in f["title"]]
d["new"].append({"role":"cartographer","cell":"D-12/b1","box":[466,1468,494,1494],"ids":["wall-54","wall-55","floor-40","wall-58","wall-59","wall-39","wall-40","floor-31","wall-43","wall-44","floor-32"],"severity":"high","category":"correctness","title":"The top of the stairs shuts the corridor under it",
"text":"The corridor from the round room to the southwest hall is the only way between them here, but wall-55 and wall-54 run right across it, so a player reads it as closed. The stairs in turn seem to end at the corridor's east wall. The zone line is at x 454; the 36 px of stairs past it, to x 490, are no way anyone walks. The game map ends the stairs at about x 470, at the corridor's west wall, and draws the corridor open all the way to the hall. E-02 draws the way past an exit as far as the game map does, so right looks like this: the stairs and their two walls stop at the corridor's west wall (x 472), and the corridor runs through with both its walls solid, with no hidden pieces (wall-58, wall-59) left over. The handoff exit-over-floor-southwest calls this end meant, but its reason speaks against a fading piece, not for covering the corridor. Also in: L-12, the same mirrored (x 1554 to 1582, y 1468 to 1494). And in F-4 and J-4, where wall-39, wall-40, wall-43 and wall-44 cross the corridor to the hall (x 789 to 811 and 1237 to 1259, y 472 to 491): there the zone line is at y 454 and the game map ends the stairs at about y 469, above the corridor's north wall."})
d["coverage"]["F-4"]="the top of the stairs crosses the corridor to the hall, see the finding at D-12"
d["coverage"]["J-4"]="the top of the stairs crosses the corridor to the hall, see the finding at D-12"
d["coverage"]["C-12"]="upper stairs, treads and walls right"
d["coverage"]["D-12"]="the top of the stairs shuts the corridor to the hall, see the finding; hall right"
json.dump(d,open(p,"w"),indent=1)
