import json
d={"format":"remapster-review-delta/1",
"summary":"The walls, floors, pits and gold follow the approved original and show what Dynamis changes: the embassy rooms, the room over the north corridor, the two rooms beside the hall and both exits are gone. One fault came over with the change on master: the names of the ways into Dynamis - Jeuno stand on the map of Dynamis - Jeuno itself.",
"remarks":{},
"coverage":{
"S1":"Place 1: the roof still stands in the texture, so the gold palace stays; its name is gone as nobody can go in (N-15). Clean.",
"S2":"Places 5, 7 and 8: the corridor is open with solid walls and its steps, as in the heights and texture. The gallery ends in a wall. The east room is gone; its vestibule is closed, and the texture shows nothing behind it.",
"S3":"Place 6: the west room is gone and its vestibule closed, nothing behind it in the texture. The ring is pale and whole.",
"S4":"Place 2: the embassy's rooms and name are gone, the door in the lower court is closed. The pits are brown up to their lines, as quadrangle-pits-brown asks.",
"S5":"Places 4, 9 and 10: the south way ends at a wall where the floor data ends; no arrow or name past it. The lifts are gold as on the game map. The rooms under the plaza are gone.",
"S6":"Place 3: the embassy's rooms and name are gone, the door is closed, the pits are brown. The dot and leader of the label dynamis-jeuno in the covered way do not belong here: raised.",
"whole":"Compared with the original, the game map, the texture and the walkable floor: no other way, wall or building differs. Two names are wrong here, dynamis-jeuno (J-10, K-10) and dynamis-jeuno-d (E-8, F-8): raised. No exits, so no arrows to check."},
"new":[{"role":"decorator","cell":"I-9/b4","box":[1126,1186,1450,1295],"ids":["dynamis-jeuno","dynamis-jeuno-d"],
"severity":"medium","category":"wrong","title":"The names of the ways into Dynamis - Jeuno stand on its own map",
"text":"The labels dynamis-jeuno (dot at 1130, 1190, text in J-10 and K-10) and dynamis-jeuno-d (dot at 815, 1131 in F-9, text in E-8 and F-8) were taken over from 243/0. There they name the ways from Ru'Lude Gardens into Dynamis (N-02). This map is Dynamis - Jeuno: the player is already inside, and the brief lists no exit to Dynamis - Jeuno or to Dynamis - Jeuno [D] here. The names promise two ways that do not exist (E-11). Right is: take these two labels and their leaders out of labels.json, and keep Quadrangle and Upper Auction House as they are. That also ends the crossing of the text dynamis-jeuno with wall-2 and wall-3. Also in: F-9, E-8, F-8, J-10, K-10."}],
"changes":[]}
json.dump(d,open("out/review-delta.json","w"),indent=1,ensure_ascii=False)
r=open("out/report.md").read()
r=r.replace("No findings. The remark quadrangle-pits-brown is followed: all five openings are brown up to their lines.",
"One finding, medium, for the decorator: the labels Dynamis - Jeuno and Dynamis - Jeuno [D] came over from the original, where they name the ways into this zone. Here they name ways that do not exist. The rest is clean, and the remark quadrangle-pits-brown is still followed.")
r=r.replace("Stairs and the lower way are as on the original.","Stairs and the lower way are as on the original. The lower way ends at the dot of Dynamis - Jeuno [D], which reads as a way out: raised.")
r=r.replace("The covered way from the lower court joins it at I-9.","The covered way from the lower court joins it at I-9. The dot of Dynamis - Jeuno in it reads as a way out: raised.")
r=r.replace("## What I am unsure of\n","## What I am unsure of\n\n- **Way out to Ru'Lude Gardens.** The brief lists one at (1200, 1260), set by hand and not exact, and says that such an exit has no label. N-02 asks for a name beside a teleport to another zone. I did not raise it; an editor may want the name there, small and pale.",1)
r=r.replace("set by hand and not exact, and says","set by hand and not exact, and says").replace("pale.\n\n- **Pits","pale.\n- **Pits")
open("out/report.md","w").write(r)
