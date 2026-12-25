import json
C=["cartographer","reviewer"];R=["reviewer"]
def e(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
h=[
e("three-trims",C,"Three trims stack in the west. ground: the halls at -2, the hall at 0 and the sunken room at -8. gallery: the ring at 4 to 6 yalms. upper: the walkways and workshops at 10 to 14, and all of the east. East of x 260 only upper has floor that counts.",[158,219,372,293]),
e("furnace",C,"The furnace (the rings the game map draws round Cid's Lab) is removed in the gallery trim, because its base covers floor at 4 yalms. Take its outline from the upper trim. The stepped inner edge of the gallery floor is only where the model's floor stops under the furnace: it is no wall.",[164,244,189,267]),
e("gallery-below",C,"Where the gallery trim has no gallery floor it also shows the halls below, already in the ground trim. Its loose slivers at (231-240, 227-243) are cut remains of the Gunpowder Room, not floor.",[158,224,260,288]),
e("sunken-room",C,"The sunken room at -8 lies under the hall floor at 0. The ground trim cuts that hall open to show it, so the round gap in the hall floor there is not real: the gallery trim has the hall floor whole. Room 310 is 94.9% visible; its own beams hide the rest.",[226,250,241,262]),
e("domes",R,"The four domes over the consulates and the Presidential Aide's Office, the dome of the President's Office and the two Cannonry roofs are removed: the rooms under them show in upper. The data calls the four domes and the two Cannonry roofs walkable; they are tiled roofs, marked notfloor. The game map fills these buildings with gold.",[264,219,370,293]),
e("towers",R,"The great tower, its chimney and the wall in front of the deck are removed in every trim: they cover the halls and walkways.",[163,223,253,289]),
e("cannon",C,"The great cannon is kept whole in the upper trim with the brick casing behind it, as the game map draws it. No floor that counts lies under it. The casing hides part of the entrance corridor at 0, which the ground trim shows.",[253,244,284,268]),
e("black-slabs",C,"The black bars and discs over the Cermet Refinery and the Darksteel Forge are the closed ends of pipes and shafts, not holes or water. The ground trim shows the two rooms without them.",[197,224,224,288]),
e("rooms-under-95",C,"Rooms under 95%: 302 (78%, the walls and fittings of the Darksteel Forge), 305, 306 and 309 (85 to 86%, small patches along the walls and furniture of the President's Office), 307 and 311 (92 to 93%, the rims of the Cannonries), 299 (94%, the counter side of the Craftsmen's Eatery). Their shapes can still be read.",[205,221,370,291]),
e("parapet",C,"At x 367 to 368 the raised wall walk at 20.8 yalms hides a strip of deck floor at 17, about 0.8 map units wide. The deck runs to the foot of the wall. The same holds, narrower, at the north and south walls.",[335,225,369,287]),
e("hills",R,"The high ground round the zone (36 to 60 yalms) is in no trim: nobody reaches it and the game map does not draw it.",[0,0,512,512])]
json.dump(h,open('out/handoff.json','w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Metalworks, 237/0: surveyor, r0

The cover passes: 98.5% of all reached floor. By trim: upper 98.9%, gallery 99.7%, ground 98.8%.

## Trims

- **upper**: the deck in the east with its rooms, and the walkways and workshops at 10 to 14 yalms in the west. Everything more than 3 yalms over that floor is cut. The great cannon is kept, as the game map draws it.
- **gallery**: the ring at 4 to 6 yalms round the furnace, and the hall floor at 0 over the sunken room. The furnace is dropped here, as its base covers gallery floor; upper still shows it.
- **ground**: the halls at -2 and 0, the workshops beside them and the sunken room at -8.

The west needs three because up to three floors lie over each other there.

## Not floor

The tiled roofs of the four round buildings on the deck and of the two Cannonries. The data calls them walkable, but the floor of each is inside and shows in upper.

## Feedback and findings

There were none.

## Unsure

- The furnace: the data has floor under its base, though the base looks solid. I showed that floor. If it should not count, the furnace can stay in the gallery trim too.
- The raised tops at 6 yalms beside the gallery, over the Blacksmiths' Guild and the room south of it, and the tops of the two workshops further east: the data calls them floor and they show in gallery. They may be only the roofs of those rooms.
- A strip of deck under the wall walk at the east end stays hidden, 27 square map units.
- Eight rooms are under 95%; `handoff.json` says why.
""")
