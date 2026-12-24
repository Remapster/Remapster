import json
def n(id,t,box,w=("decorator","reviewer")): return {"id":id,"for":list(w),"text":t,"applies_to":{"box":box}}
H=[
n("coast-from-game-map","The coast follows the data where it has ground, about x 618 to 1180 in the south and x 864 to 1127 in the north. Everything west and east of that is drawn from the game map, because the data has no ground there. The coast ends open at (586, 304), (296, 346), (1962, 576) and (1972, 806), as on the game map.",[270,290,1980,1120]),
n("sea-and-stacks","The sea lies outside the coast lines and is not drawn. The closed shapes in the south are sea stacks, 12 in all, large and small: cut them out of the water. The south cave also lies in the sea south of the coast, so the water must stay off its floor.",[760,1020,1240,1450],("decorator",)),
n("great-wall","The great wall is drawn as one straight line at x 806, open from y 759 to 777 for the way to the tower. The scalloped foot in the data is left out on purpose. The two diamonds at (825, 746) and (825, 790) are the feet of its buttresses. The wall and its buttresses, a white shape on the game map, are a landmark still to be added on top.",[790,696,852,848]),
n("tower-surroundings","Delkfutt's Tower is a landmark still to be added at about (731, 768), radius 43. The context floor from (792, 768) runs on under its edge. The faint cliff lines north and south of it end at the tower. The game map also has a lobe west of the tower: it is left out, because the west cave runs there and the data has no such ground.",[640,696,810,850]),
n("cave-dead-ends","The arms ending at (753, 588) and (691, 754) are closed on purpose: the data ends there and the brief has no exit.",[646,584,762,762]),
n("north-west-cave","The game map does not draw this cave. It is drawn with solid walls and floor, not as a covered way, because it has two chambers and side arms.",[456,584,860,762]),
n("pit","The ring at (1008, 944) is the edge of a pit about 15 yalm deep that nobody reaches. Its bottom is floor in the drawing, as the brief lists it. The game map fills it with the colour of the sea; the data has no water there.",[996,932,1020,956]),
n("conduits","The pale conduits are not drawn as walls, also where the traced lines run along them in the south cave, at about (1176, 1184) and (1155, 1325). They are landmarks still to be added.",[836,790,1250,1380]),
n("cave-rocks","The small rocks inside the caves, 4 by 7 px each, as at (775, 650), (762, 662), (634, 726) and (1158, 1194), are left out on purpose.",[628,640,1166,1202],("reviewer",)),
n("plateau-ledges","The half-strength lines on the plateaus are ledges the game map draws. Nobody reaches them, so they carry data-unreached. Some of their ends are open on purpose.",[650,660,1215,1040]),
n("narrow-ways","At (976, 904) both plateau walls are set 1 to 3 px back from the floor's edge so that the way stays open. The coast runs unbroken through (817, 1004).",[812,890,992,1010],("reviewer",)),
]
json.dump(H,open('out/handoff.json','w'),indent=1,ensure_ascii=False)
