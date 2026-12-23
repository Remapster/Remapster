import json
C="cartographer";R="reviewer"
def f(i,who,text,box=None):
    d={"id":i,"for":who,"text":text}
    if box: d["applies_to"]={"box":box}
    return d
H=[
f("two-layers",[C,R],"Boxes and positions in this file are map units (px / 4). Layer street is the place from above, with the manors from outside. Layer under holds only what lies below it: the six rooms, the canal passage and the ground under the west end of the tower bridge. Everything else is dropped from under on purpose."),
f("manor-terraces",[C,R],"The flat roofs of the five manors are walkable floor: an outside stairway behind each house climbs from the hill to the terrace (seen in 3D at the House of the Hero, stairs at (242, 91), and at Yoran-Oran's, (173, 148)). The room lies under the terrace, on layer under. The round turret in the middle is a solid roof ornament with no floor of its own."),
f("tower-inside",[C,R],"The white disc inside Heavens Tower is no floor and no water: it is the solid core of the tower, and nothing at floor height is modelled there. The game's map fills it as a building. Only the short entrance corridor (253 to 259, 202 to 218) is floor, at 16.8 yalms, level with the ring. The trim removes the trunk and the crown because they hide the corridor and most of the islands.",[228,165,284,222]),
f("canal-passage",[C,R],"On layer under: the passage from door _6n8 at (259, 99.5), 2.5 yalms, down the stairs to the exit to Toraimarai Canal at (241, 117), -0.1 yalms. The hill and its paths, 8 to 14 yalms, lie over it on layer street. The strip of grass outside the door at (260, 98) is the path that leads to it.",[237,96,262,125]),
f("tower-bridge-west-end",[C,R],"The plank bridge to Heavens Tower starts on the hill at (197, 230), 10 yalms, and passes over a grassy slope 3 yalms lower. Layer under shows that slope. Its lines along the straight outer borders of the two ground tiles (x 192, y 192, y 256, x 219 to 225) are cut edges, no walls: use only what is in this box, the rest is on street.",[196,221,207,232]),
f("boulders",[C,R],"Pieces P5 at (169, 394) and P6 at (169, 188) in the brief are the tops of boulders, marked as no floor. They are no bars over a way, though the brief says P5 crosses the street."),
f("forest-ground",[C,R],"The swamp forest round the water counts as reached floor in the data and shows on street, with its trees cut away. The game's map leaves it blank and draws only the islands, the bridges and the roads. The straight stepped outer borders are where the ground model ends, no walls. I could not tell from the data whether a player can get onto the forest ground, so it stays in the count."),
f("water-frames",[C,R],"The long double lines south of the tower (247 and 265, 230 to 302, and again at 384 to 400) and the ring at (211, 294) stand in the water. Nobody walks there."),
f("map-shapes-removed",[R],"Shapes of the game's map that the trim removes: the filled body of Heavens Tower (its trunk and crown hide the ring, the corridor and the islands). The manors and the consulate stay on street from outside. On layer under their roofs are off, to show the rooms."),
]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/notes.md','w').write('''# Windurst Walls, map 1: survey notes

## Layers
- `street`: islands, bridges, the ring round Heavens Tower, the manors from outside. A cut 3 yalms over the floor takes away the great tree and the forest's leaves. The manors and the consulate are kept whole: their terraces are floor, reached by outside stairs. Ground that rises steeply in the south is kept so that the cut leaves no holes. Trees behind the residential gate that stood on nothing are dropped.
- `under`: the five manor rooms and the consulate, the passage to Toraimarai Canal below the House of the Hero's hill, the slope under the west end of the tower bridge. All outdoor objects are dropped.

## Cover
Passes: street 99.4%, under 98.9%, all floor 99.4%, every room over 98%. What stays hidden is mostly tree roots and shrubs in the forest.

## Marked as no floor
Two boulder tops: (169, 394) and (169, 188).

## Notes and findings
None this round.

## Unsure
- The forest ground round the swamp: the data says it is reached, the game's map leaves it blank. I left it in the count. It makes up much of the floor total, so the cover figure says little about the islands alone; those I checked by eye.
- The core of Heavens Tower is empty in the picture, since nothing at floor height is modelled there.
- The manor terraces: the stairs were seen in 3D at two manors. The other three use the same house model and are taken to be the same.
- The two boulder tops may be climbable. Neither leads anywhere.
- A small hole at (322, 446), beside the road to Windurst Woods, is left in the picture; no counted floor is lost there.
- Wall lines use the default settings.
''')
