import json
B=["cartographer","reviewer"]
h=[
("removed-above",["reviewer"],"There is no game map to compare with. The one cut takes off the domed roof and upper walls of the throne room, the roof over the terrace's west side, the tall spikes on the parapets and the two horned towers above the cut. The floor under them shows. Small white holes along the parapets (such as map units 300,238 and 326,245) are spikes cut open, not gaps in the wall.",[92,170,420,336]),
("north-ground",B,"The ground north of the terrace counts as level 0 in walkable.geojson, the same ground to the south does not. The shape is the same on both sides: a slope outside the parapet, 1 to 4 yalm below its top. The data joins the north side only across the red barrier near px 1444-1672, 924-992. brief.md doubts part of it too (I-7). I found no way onto it in the pictures, so treat both sides alike. Whether they are drawn pale or left as bare paper is for the reviewer. The trim shows both.",[243,176,419,334]),
("parapet",["cartographer"],"The terrace and bridge have a parapet on both sides, the pale raised band between the walked floor and the slope outside. The preview has lines on only some of it: draw both sides through, from map units 243,214 and 243,298 to the east end. The curved row of low blocks across the terrace at x 256 to 292 (mesh gert01a) is only about 0.1 yalm over the floor at 291,256: no wall there.",[243,210,420,302]),
("terrace-wall-hole",["cartographer"],"The white strips at map units 243-265, 211-217 and 295-300 are the thick outer wall of the terrace, its top cut away. They are wall, no gap or way.",[243,210,266,301]),
("hall-sides",["cartographer"],"The long side walls of the west hall have no line in the preview; no tracing value I tried brought one. The hall is closed: draw them at y 237 and y 274.5, from x 92 to x 154, and close the west end at x 91.",[90,236,156,276]),
("dais",B,"The hall west of x 127 is out of reach in the data, but at the same height (172.0) as the floor before it, with nothing to see between them. The brief lists it as floor no path reaches. It is one hall in the pictures: draw it as floor of the same hall. The blue eight-sided thing at 106,256 is the raised slab (mesh hitugi) with six small coloured blocks before it, not water.",[91,236,128,276]),
("ring",["cartographer"],"Round the throne room walkable.geojson has a scalloped edge. The strip between it and the wall is a low sloping foot of the wall. The wall is the smooth outline in the texture and the preview lines.",[163,212,250,301]),
("braziers",["cartographer"],"The orange spots by the doorway (243 and 259, y 245 and 267) and at 152,243 and 152,269 are stands (mesh tourou by the doorway) about 3 yalm high. The floor goes on round them.",[150,240,262,271]),
("east-end",B,"The bridge ends at x 419 because the data ends there. No exit or passage lies there, so E-01 asks for a wall line across the end.",[414,234,420,278]),
]
json.dump([{"id":i,"for":f,"text":t,"applies_to":{"box":b}} for i,f,t,b in h],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Throne Room, 165/101: surveyor, r0

## Trims
One trim, `arena`. All floor people reach is on level 0 and none of it lies over other floor. One operation: a cut 3 yalm over the floor, for the roofs, upper walls, spikes and towers.

The cover passes: 99.9% of the target and of all reached floor is visible. The hidden rest is under the stands beside the doorway.

## Floor no picture shows
Ten patches, none reached. Eight are inside the throne room, 2.5 to 13 yalm over its floor, or by the west hall; by their heights and places I take them for ledges on walls and pillars. One, at px 1004,1193, is the top of the terrace's outer wall. I looked at the room and the terrace in 3D, not at each patch on its own. None has a trim.

## Wall lines
The defaults stay. `reach_yalm` 4 and 6, `waist_yalm` 0.5 and `cliff_drop_yalm` 0.5 changed nothing; `city_shortest_line_yalm` 2 added mostly small things. The side walls of the west hall and much of the parapet have no line; the handoff says where they run.

## Remarks and findings
None this round. There is no game map to compare with.

## Unsure
- The slope outside the parapet: the data calls the north side walkable and the south side not, though they look the same. I took nothing out of the count; the handoff asks for both to be drawn alike.
- The west end of the hall is out of reach in the data, with nothing to see that stops people. An unseen wall is likely, but I could not confirm it.
""".replace("Eight are inside the throne room, 2.5 to 13 yalm over its floor, or by the west hall;","Nine are inside the building, 2.5 yalm or more over the throne room's floor;"))
