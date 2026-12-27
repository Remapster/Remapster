import json
C="cartographer";R="reviewer";D="decorator"
def e(i,f,t,b=None):
    x={"id":i,"for":f,"text":t}
    if b: x["applies_to"]={"box":b}
    return x
h=[
e("two-trims",[C,R],"gardens is the main picture: upper terraces, walkways, bridges and the courts open to the sky. undercourts serves only for the floor and walls that run on under those decks: in the outer islands the court at 24 yalm under footbridges and stairs at 40, in the middle islands the ground at 2 to 8 under walkways at 20 and 36, in the south the ground at 24 to 32 under bridges at 40. Undercourts also shows undersides of terraces, cut towers and the cut ring: these are no floor there, take no lines from them."),
e("sky-sheets",[C,R],"The data has large flat sheets of floor at -3, 14.9, 28, 44.5 and 53.6 yalm under the islands. Nothing is drawn there in the game, one sees sky. They are marked as not floor in the trim. Draw no floor or wall for them, though walkable.geojson and the brief list them and some count as reached. The land ends at the island edges."),
e("islands-float",[C],"Every island floats: its outer edge is a drop into the sky all round, so it needs a line even where the wall lines have gaps. The gaps in the preview are mainly along parts of the outer rims, on the four long spokes and the two pipes."),
e("scenery-no-lines",[C,D,R],"The wall lines are missing or partial round the shrine's dome, the heads of the five teleport towers, the tower of the Hall of the Gods, the spokes and the ring, because no floor is near. The game map draws all of them. Take their outlines from the gardens picture and the game map."),
e("dome-and-towers-cut",[R,C,D],"The game map draws the shrine's dome with its ribs, the five egg-shaped towers and the southern tower. The gardens trim cuts them 3 yalm over the nearest floor, since each hangs over floor at its entrance (rooms 524, 526, 531 to 535). Their outline stays about as it was, the tops and ribs are gone: see the game map, or view with --trim none. The grey inside is the hollow of the building, not floor."),
e("shrine-porch",[C],"The dark strip inside the dome is the way into The Shrine of Ru'Avitau (room 526), walkable up to its zone line.",[252,259,260,288]),
e("ring-kept",[R,C],"The ring round the shrine and its four short inner spokes are kept, as the game map draws them. Nobody walks there. The wood on the ring is removed; the game map does not draw it.",[208,197,304,277]),
e("shards-removed",[R],"Small rocks floating between the islands (meshes lnd_a and lnd_b) are removed: no floor on them, and the game map draws none."),
e("plants-removed",[R],"All trees, bushes, ivy and grass are removed. The game map draws no trees."),
e("courts-not-rooms",[C,R],"The brief calls seven areas 'floor behind a door' (doors _3m2 to _3mb). From the pictures they are courts open to the sky. The 2.4 yalm 'doors' stand where the brief lists pincerstones, and the meshes there are named com_wrp: they look like teleporters, not doors. I suggest drawing the areas as street, with no room outline."),
e("open-air-rooms",[C,R],"Rooms 536 to 539 are the four outer islands and 531 to 535 the landings of the teleport towers; 524 is the landing before the Hall of the Gods. They lie under the sky and the game map draws them as islands. An island edge fits them better than a room outline. Room 525 is only small spots on the southern island."),
e("broken-walkway",[C,R],"In the north-west the outer walkway is broken on both sides of the middle island: it ends in rough edges at about (197, 180) and (209, 171), and the pictures show sky between. The game map draws it whole. The other three groups have it whole.",[190,165,216,188]),
e("black-pits",[C,D],"The dark strips in the courts are basins the data flags as water (16 to 18 yalm in the side groups and the south, 32 beside the shrine's bridge). They are black in the pictures. The game map shows filled shapes, not water."),
]
json.dump(h,open('out/handoff.json','w'),indent=1)
