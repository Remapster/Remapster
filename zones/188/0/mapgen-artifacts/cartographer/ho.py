import json
B=lambda *b:{"box":list(b)}
DR=["decorator","reviewer"]
h=[
("no-exits",["reviewer"],"The zone has no exits, so svgq reach counts the whole walkable map as one island. That is no mistake.",B(740,600,1215,1370),True),
("palace-gold",DR,"Place 1: only the rooms inside the palace are gone. The building still stands and the game map fills it with gold, so its plain floor stays, with no outline and no rooms (R-06). It shows as an island on purpose.",B(945,548,1103,617),True),
("ring-unreached",["reviewer"],"The ring round the hall is reached by nobody, as on the original.",B(862,710,1186,953),True),
("embassies-gone",DR,"Places 2, 3 and 4: the embassy rooms under the plaza and the back passages between them do not exist here, so their outlines are gone. The three doors in the lower court still stand but are shut: the dashed line under each balcony is closed at the door. Please put no label or room decoration there.",B(890,1052,1160,1300),None),
("reception-gone",DR,"Places 7 and 8: the room over the north corridor is gone; its door on the gallery is shut with nothing behind it. The gallery now ends in a wall at y 798, and the lower corridor to the palace garden, dashed on the original, lies open with solid walls. The ring's ends were drawn on by 6 px to meet it. The game map still draws the old room, wider than the corridor: a known difference.",B(970,700,1078,810),None),
("hall-side-rooms-gone",DR,"Places 5 and 6: the two rooms beside the hall do not exist here; the 3D view shows open sky behind their shut doors. Their floor is taken out (T-04, F-04). The game map still fills both spots with gold (R-06), so whether gold belongs there is for the reviewer to decide; as drawn, the map suggests none.",B(898,786,1150,848),None),
("south-gate-closed",DR,"Place 9: the exit is gone. The walkable floor ends at y 1362, so the wall closes there, although the pictures show the paving running on behind it. The gate building's outline stays, as the game map draws it. No exit label or arrow.",B(988,1336,1060,1428),None),
("lifts-closed",DR,"Place 10: the exit is gone, but people can still step into the two lift cages, so their floor is map floor now, with a wall round its end. The narrow pillar between the cages is left out. The game map has gold over this spot. No exit label or arrow.",B(1153,1227,1208,1292),None),
]
json.dump([dict({"id":i,"for":f,"text":t,"applies_to":a},**({"meant":True} if m else {})) for i,f,t,a,m in h],open('out/handoff.json','w'),indent=1)
