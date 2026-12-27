import json
C=["cartographer","reviewer"]
def h(i,b,t,f=C):
    d={"id":i,"for":f,"text":t}
    if b: d["applies_to"]={"box":b}
    return d
L=[
h("pit-floor",[224,208,288,272],"The dark paving round and under the hall's platforms is a floor at -64, 16 yalms below the platforms at -48. The data counts it as walkable, but no stair, ramp or door down to it was found, so take it as a pit nobody walks in, by the style guide's rules for holes and pits. It stays on the map. The edges of the platforms and the hall's own walls border floor people do walk on, so they are not lines of an unreached area (F-03). The game map draws the hall as one plain square. The hall trim shows the pit between the platforms, the pit trim shows all of it. The small squares and the two circles in the pit trim are the piers and round bases that carry the platforms: no walls of the map."),
h("hall-walls",[224,208,288,272],"The outer walls of the hall are traced in the pit trim only. In the hall trim they are missing: take them from the pit trim, they are the same walls."),
h("laid-floor",None,"All floor of this map is laid stone and all walls are built: rooms, corridors, platforms and pit. No natural ground was seen."),
h("stair-corridor",[172,212,224,260],"A stair corridor goes down from the hall's west side, from -48 to -64, and ends in a straight edge at (176, 240). The game map does not draw it. Its data stops there: in the view of the whole zone the corridor is open at that end, with nothing beyond and no wall across. No passage is listed for it. Few of its side walls are traced: take them from the edge of its floor."),
h("corridor-door",[204,228,212,235],"Across this corridor, at (208, 231), stands a built wall with door _i99 in its middle. The door is about 3 yalms wide, the corridor 8: the wall lines on both sides of it are real, and the opening has the width of the door."),
h("corridor-crossing",[204,244,210,252],"The upper west corridor at about -16 passes over the stair corridor at about -50. They do not meet. The hall trim shows the upper one, the pit trim the lower one. The dark collar round the end of the upper corridor in the hall trim is a strip left of the lower corridor's vault, not a wall."),
h("corridor-cuts",[204,244,308,252],"The upper west corridor stops at (208, 248) and the upper east one at (304, 248) because this map's data is cut there: they go on into map 9/12. The game map draws both on to the hall's side, over floor this data does not hold. They are passages: leave both ends open. The short traced lines at the east end, near (304, 248), are not a wall across it."),
h("side-stairs",[224,250,288,280],"The two side stairs of the hall climb south and this map's data ends on them, at (229, 259) and (282, 259), about -38. The walk along the south wall that they lead to belongs to the data of map 9/14, so no trim here shows it. The last drawing has it on purpose, after F001. Whether it stays whole or becomes only the short way past a passage (Z-02, E-02) is for the cartographer and the reviewer to settle; the trims do not decide it."),
h("lift-shafts",[235,219,277,229],"The two round platforms, centres (240, 224) and (272, 224), are the lifts to maps 9/12 and 9/13. The style guide wants a plain platform with the label \"Elevator\" (E-10). The open arch rings stacked over them were removed: they are ornament and hid the platforms' edge. The game map does not draw them.",["cartographer","decorator","reviewer"]),
h("removed-shapes",None,"Apart from ceilings, no shape the game map draws was found removed by the trims.",["reviewer"]),
]
json.dump(L,open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write("""# Pso'Xja, map 9/15: trim notes

## This run
The ticket asks to bring the drawing to today's style guide. Both trims were checked against it and `trim.json` is unchanged: every floor shows, and no change was needed for the new rules. Walls, floors, exits, pits and labels are drawn by later roles; the handoff now tells them what the guide needs to know here.

## Trims
- `hall`: the platforms at -48, the small rooms and all corridors, as on the game map, plus the stair corridor in the west. Ceilings are cut 3 yalms over the floor; the hall ceiling and the arch rings of the lift shafts are dropped.
- `pit`: the floor at -64 under the platforms, and the stair corridor where the upper west corridor covers it. A trim of its own, since the platforms lie over it.

Not counted as floor: arch rings, wall ledges and mouldings, ceiling beams and column tops.

## Cover
hall 99.4%, pit 99.8%, all floor 99.3%. Passed. "Floor no picture shows": none.

## Wall lines
Six tracing settings were tried on both trims, none saved.
- `city_deepest_line_yalm` 20 brings the hall's outer walls into `hall`, but also piers from under the platforms. `pit` has those walls already.
- `city_shortest_line_yalm` 2 adds 23 lines in `hall` and 20 in `pit`, nearly all under 8 yalms.
- `waist_yalm` 0.5 adds 39 px in `hall` and nothing in `pit`. `shortest_line_yalm` 4, `cliff_drop_yalm` 0.5 and `reach_yalm` 4 change no line count or length.

## Handoff
New: `hall-walls`, `laid-floor`, `corridor-door`, `side-stairs`. Made clearer: `pit-floor`, `stair-corridor`, `corridor-cuts`, `lift-shafts`.

## Findings and remarks
None open.

## Unsure
- Whether players can get into the pit. The data says walkable; no way down was found. It is kept as floor.
- Where the stair corridor leads: its floor ends at (176, 240) with nothing beyond in the zone.
- Whether the walk along the hall's south wall should stay whole on this map, as its data is that of map 9/14.
- A thin collar of vault is left at (208, 248) in `hall`. It hides very little floor.
- The wall lines stay sparse along the stair corridor and parts of the side stairs.
""")
