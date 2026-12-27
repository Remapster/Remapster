import json
h={e['id']:e for e in json.load(open('out/handoff.json'))}
B=['decorator','reviewer']
def put(i,t,box,**k): h[i]={'id':i,'for':B,'text':t,'applies_to':{'box':box},**k}
put('floor-holes',"The small square in the middle of each of these two rooms, (924,988) to (932,996) and (1116,1052) to (1124,1060), is a hole in the floor, open to the room below (W-11), marked data-hole. compose fills it. It gets no red arrow any more: the arrows drop-west and drop-east of the last run (F002) go out.",[920,984,1128,1064])
put('shaft-storeys',"The game map draws the round shaft as an empty circle. Here the outer ring is two curved stairs that climb from -16 to 0, and the brown ring inside is the open shaft, a pit (W-12). The round platform at -16 stands in it, with a bridge to the south. The line across the south end of the bridge, at y 1068, is the edge of the stair above it, not a wall that shuts it. The four north and south balconies are at -16 and pass under the stairs, so the ring's outer line runs unbroken across them for the same reason. The dashed and faint lines are walls and edges under the stairs and upper balconies.",[964,964,1084,1084])
put('shaft-pit',"The open ring is marked data-pit because W-12 names the open shaft round the lift in Pso'Xja. The data does have floor at its bottom, at -32, and calls it reached. That floor is left out on purpose. If an editor wants it as a hole, change data-pit to data-hole on wall-td5423.",[979,979,1069,1069])
put('lift',"The round platform is the lift @091 down to map 9/0. The inner circle of the last run, the edge of the lift's opening, is left out: a lift is a plain platform (E-10). Its label is to read Elevator, not Lift, and the decorator's own circle there is no longer needed.",[1003,1003,1045,1045])
put('stairs-seen',"Stairs seen in the pictures, left as plain floor. The two curved stairs of the shaft ring. The entrance corridor, y 784 to 944. Each of the four corner corridors has two flights: x 904 to 954 (mirrored 1094 to 1144) on the arm to the north or south rooms, and y 902 to 952 (mirrored 1096 to 1146) on the arm to the side rooms.",[838,740,1344,1210])
put('stair-west',"This piece of stair goes on under the balconies at 0 to its north and south. reach sees an island because it does not follow the stair under them.",[966,1008,981,1040],meant=True)
put('stair-east',"The same as stair-west, on the east side.",[1067,1008,1082,1040],meant=True)
json.dump(list(h.values()),open('out/handoff.json','w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Report, map 9/2, r0 of the regeneration

No feedback and no findings to answer. The drawing was brought to the style guide of today.

Changed:
- The open ring of the round shaft is now a pit (W-12), one closed line round the ring, along the bridge and round the platform. Its floor at -32 is taken out.
- The inner circle on the platform, the edge of the lift's opening, is left out: a lift is a plain platform (E-10, W-12).
- The way past the exit has solid sides that fade. compose had judged it covered, but the same roofed corridor lies on both sides of the zone line, and the game map draws it openly.
- The balcony walls end inside the ring's line, so that no tip pokes out (W-04).
- Heights for the tone: lowest -84, main floor -24, highest 36 (before: -76, -16, 44). With the old values the rooms at 0 lost their lighter tone once the shaft's floor was gone, except the two over other rooms.

Kept:
- The two floor holes were marked as holes already.
- Rooms, corridors and their doorways: built walls, at their true width. They are halls, so floor with walls (R-02).
- The two lower rooms, dashed 4 px inside their true walls. At their true place the upper rooms' walls would hide them.
- Pillars, door jambs and arches stay left out, and so does the bend east past the exit.

Unsure of:
- The pit. W-12 names this kind of shaft, but its own check asks for no walked floor at the bottom, and the data has floor there at -32 and calls it reached. An editor may prefer a hole.
- The main height of -24 is set by eye for an even picture. It is not the middle of the walkable area that H-01 describes.
- Whether the inset of the dashed rooms reads better than a line at the true place.

For the decorator: the red arrows at the holes go out, and Lift becomes Elevator. See the handoff.

The lines were edited by hand this time. `mapgen-artifacts/draw.py` writes the old drawing and is out of date.
""")
