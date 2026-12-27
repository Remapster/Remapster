import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map has the look of today's style guide: built and natural walls, laid and natural floor, fading passages, dashed lower ways, the red one-way arrow, no labels where the game map has none. The ways, rooms and levels are right. One thing is wrong: the two channels south of the middle platform are drawn as water, but they are dry and people walk through them. The rest is small and for compose."
d['coverage'].update({
"H-4":"the passage to map 2 fades at its end; the arrow's head covers the last bit of it, its border pales the walls",
"H-5":"terrace over the dashed passage reads right, so door _479 with no line is meant; the arrow's border pales ledge-4",
"G-6":"west bridge, ramps and uneven south wall right; the ramp ledge ends square at 925,722",
"H-6":"platform, bridges, spurs and steps right; the two channels are dry ground, not water",
"G-8":"south-west room and hall match the game map; lever _m73 needs no opening",
"H-8":"cross halls and south-east room match the game map; lever _m72 needs no opening",
"H-9":"two flights of steps confirmed in 3D, the passage east fades as on the game map"})
def f(role,cell,box,ids,sev,cat,title,text): return dict(role=role,cell=cell,box=box,ids=ids,severity=sev,category=cat,title=title,text=text)
d['new']=[
f("decorator","H-6/b3",[974,779,1010,816],["water.channel-west","water.channel-east"],"medium","wrong","The two channels are drawn as water but are dry",
"water.channel-west and water.channel-east colour the two trenches south of the middle platform as water. In the 3D view (from 985,798 and 979,812, also with --filter dark) they have a bare earth bottom and no water surface. The height map puts the bottom at 55.35 to 55.4 yalm, and the data's water is at that same height, 55.3 to 55.6, so there is no depth of water. They are only about 0.6 yalm deep and in the walkable floor, so they are no hole or pit either. Right: take out these two water shapes and keep the six fire bowls bowl-channel-1 to bowl-channel-6. The cartographer has a finding to put the floor back."),
f("cartographer","H-6/b3",[974,779,1010,816],["floor-3","wall-t15382","wall-1","wall-2","wall-3"],"medium","missing","The floor is cut out at the two dry channels",
"floor-3 has two openings at x 976 to 982 and x 1002 to 1008, y 781 to 814, made for water. There is no water: the trenches have a bare earth bottom at about 55.4 yalm, 0.6 under the ground beside them at 56, less than the climb of 1 yalm, and walkable.geojson has them as floor. Right: close the two openings, so that the natural ground of floor-3 runs on through the channels. The lines along their long sides (wall-t15382, wall-1, wall-2, wall-3) can stay as the edges of a sunken channel (W-08), thin as now and not as walls. No data-hole or data-pit. The decorator takes out the water."),
f("compose","H-5/b1",[980,528,1004,632],["one-way-north","ledge-4","wall-9","wall-10"],"low","readability","The one-way arrow's light border pales the walls and the ledge",
"The stencil is 112 px long and its head about 21 px wide, in a corridor of 12 px. Its light border lies over wall-9, wall-10 and ledge-4 and fades them to a grey brown, so the ledge the arrow crosses is hard to see, and the tail ends on wall-10. The decorator cannot make the stencil smaller. Right: the border lightens the floor but not the lines, or a smaller arrow for narrow ways. Also in: H-4."),
f("compose","H-6/d1",[920,700,1064,726],["ledge-tb7ff7","ledge-t8f785"],"low","design","Two ledges that end in the open are cut off square",
"ledge-tb7ff7 ends in the open at (925,722) and ledge-t8f785 at (1059,722), where the two ramps come together. Both ends are square and at full width. Right: they taper to a point (W-10). The other ledge ends there, at (933,708) and (1051,708), are the side of a way and are fine. Also in: G-6.")]
d['changes']=[{"id":"F003","status":"fixed","why":"both walls now run on past the ledge and past y 576 over floor-2, and fade out towards y 544 as at the east end"}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 151/4

- The map has the look the ticket asks for. The two channels south of the middle platform send it back.
- The channels: the data flags them as water, at the height of their own bottom. The 3D view and the heights show dry trenches 0.6 yalm deep. I am not certain that the 3D view would draw a water surface if there were one; the equal heights are the stronger reason.
- Whether such a shallow channel keeps a line along its sides is open to reading: W-05 gives none to steps under 1 yalm, W-08 gives one to a sunken channel. I let the thin lines stay.
- The one-way arrow is larger than the corridor it stands in. Only compose can change that, or a smaller stencil. I did not ask for a longer way north, as the head would cover the walls there too.
- The arena, trap room and north corridor are not on the game map. I judged them by the data and the 3D view only.
- The earlier map had the name "Trap Floor". It is gone on purpose: neither the game map nor a remark names it (R-07).
""")
