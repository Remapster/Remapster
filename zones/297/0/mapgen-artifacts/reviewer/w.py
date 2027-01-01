import json
d={"format":"remapster-review-delta/1",
"summary":"Walls, floors and closed ways follow the original and show what this zone closes. The regeneration brought in two names from the original, Dynamis - Jeuno and Dynamis - Jeuno [D], that mark ways into Dynamis. Here they name ways that do not exist, one of them at the spot of the real exit to Ru'Lude Gardens.",
"remarks":{},
"coverage":{
"S1":"the palace stands as a gold shape, closed along its front wall, with no floor behind it and no name; the steps to the shut door are as on the original",
"S2":"the corridor lies open with solid walls and its four steps, the gallery is closed at its north door, the east vestibule ends at the gold block; heights and texture agree",
"S3":"the west vestibule is closed at the gold block, which keeps its shape without a name (N-15)",
"S4":"the exit's floor is closed all round, as it should be; the dot on it belongs to dynamis-jeuno-d, a name that is wrong here, see the new finding",
"S5":"the embassy rooms are gone, the porch is closed under its balcony, beds and plaza as in the texture",
"S6":"the south gate is closed, with no floor, name or arrow behind it; the lifts end at the gold; the south porch is closed; heights and texture agree",
"S7":"the embassy rooms are gone and the porch is closed; the dot at the lower edge belongs to dynamis-jeuno, a name that is wrong here, see the new finding",
"whole":"same ground, rings and platforms as the original but for the listed places, and the walkable floor and texture show no other way; the only fault is the two names of ways into Dynamis, taken over from the original"},
"new":[{"role":"decorator","cell":"F-9","box":[625,1032,820,1136],"ids":["dynamis-jeuno-d","dynamis-jeuno"],
"severity":"high","category":"wrong","title":"Two names mark ways into Dynamis that are not here",
"text":"The labels dynamis-jeuno-d (\"Dynamis - Jeuno [D]\", dot at 815,1131) and dynamis-jeuno (\"Dynamis - Jeuno\", dot at 1130,1190) came over from the original, 243/0. In Ru'Lude Gardens they name the ways into the two Dynamis zones. This map is Dynamis - Jeuno [D] itself, and the brief's table of exits has one way out only: Ru'Lude Gardens at (810, 1118). So the first name gives the zone the player is already in, with its dot at the very spot of the real exit, where it contradicts exit-rulude just below; the second promises a way to another zone in the covered way, where there is none. The names are right on the original (N-02), but this is a place where the game differs (E-11: a closed way has no name). Right looks like: both labels are out of labels.json, with their leaders, and exit-rulude stays as it is, the only name at that spot. Also in: E-8, I-9, I-10, J-10, K-10."}],
"changes":[]}
json.dump(d,open("out/review-delta.json","w"),indent=1,ensure_ascii=False)
p="out/report.md";s=open(p).read()
i=s.index("## Routes")
s="""# Review r0, 297/0 Dynamis - Jeuno [D], regeneration ticket

One finding is new, high, for the decorator: the names Dynamis - Jeuno [D] (F-9) and Dynamis - Jeuno (I-9) came over from the original, where they mark the ways into Dynamis. Neither way is on this map. The seven spots and the whole map beside its original show no other fault. This review walked the routes near the two names again; the other lines are kept from the last run.

"""+s[i:]
s=s.replace("The exit has its name just below its floor since r1. Clear.","The exit has its name just below its floor, but a second name, Dynamis - Jeuno [D], now points at the same spot. Raised.")
s=s.replace("- Quadrangle to the lifts, I-8, I-9, I-10: down the stairs, ends at the gold recess. Clear.","- Quadrangle to the lifts, I-8, I-9, I-10: down the stairs, ends at the gold recess. Clear.\n- Lower court to the lifts, H-9, I-9: through the covered way under the plaza. The way is open, but the name Dynamis - Jeuno points into it as if an exit were there. Raised.")
s=s.rstrip()+"\n- The two names carry the note \"feedback: dynamis-name\", but this map has no feedback file. I take that remark to be about the original. If the editors want the names here too, the finding falls. A later regeneration may bring them in again.\n"
open(p,"w").write(s)
