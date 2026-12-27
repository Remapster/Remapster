import json
w=["Fourth Floor stands centred under the title, in the size of the other floor names.",
"Eighth Floor stands centred under the title, in the size of the other floor names.",
"Ninth Floor stands centred under the title, in the size of the other floor names.",
"Sixth Floor has the type place and is centred at x 1024, like the five others.",
"The ledge closes the head from (775,832) to (813,832), along the edge in the height map. The arc over the flat floor is gone and the foot is open. It now matches the stairs on 157/4 and 157/8. Whether a ledge may cross the way on to the next map is the same question on all three maps, and one for the editors.",
"The outer wall runs whole from (775,832) to (830,777), with floor and steps inside, like the stairs on 157/5 and 157/9.",
"The jogs are gone at every doorway; the corridors run straight in, 28 px wide, as on the other maps.",
"Four bowed sides with corners at (974,974) to (1074,1074). Compared with wall-t01488 of 157/8: same corners, sides within about 1 px.",
"Four bowed sides with corners at (974,974) to (1074,1074). Compared with wall-t01488 of 157/8: same corners, sides within about 2 px.",
"The outline has the class and strength of the other maps.",
"The outline has data-unreached and is as pale as on the other maps.",
"The outline is centred on (1024,1024), as on the other maps.",
"The outline is centred on (1024,1024), as on the other maps.",
"The outline is centred on (1024,1024), as on the other maps.",
"All four platforms have three thin lines across the way up, as on 157/4, 157/6 and 157/9.",
"The ring is gone and the hole stays, as on 157/5.",
"The ring is gone; the platform looks like those on the other maps."]
json.dump(dict(format="remapster-review-delta/1",summary="All 17 findings are fixed. The six maps now share one drawing of the tower's outline, the pillar, the doorways and the platforms, each names its floor, and the stairs between them agree. Nothing new.",new=[],changes=[dict(id=f"F{i:03}",status="fixed",why=t) for i,t in enumerate(w,1)]),open('out/review-delta.json','w'),indent=1)
