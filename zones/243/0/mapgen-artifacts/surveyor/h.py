import json
C=["cartographer"];R=["cartographer","reviewer"]
def e(i,f,t,b=None):
    d={"id":i,"for":f,"text":t}
    if b: d["applies_to"]={"box":b}
    return d
H=[
e("three-levels",["cartographer","reviewer","decorator"],"gardens is the map as walked from above: the plaza (0), the quadrangle (-9), and the palace ground floor (-2) with rooms 438 to 441. gallery is the palace's upper floor (5 to 7.8), over that ground floor and reached by the stairs in the hall. embassies is the lower level (-9): the quadrangle again, rooms 431 to 436 with their back passages, and the underpass."),
e("embassies-under-paving",R,"Rooms 431 to 436 lie 9 yalms under flat garden paving. In gardens and gallery the tracer still gives lines along these rooms' walls; they are not walls of the plaza. Take the rooms' outlines from embassies.",[221,263,291,326]),
e("underpass",R,"The way from the quadrangle to the eastern stairs and the Mog House lifts runs under the plaza here. The floor below shows only in embassies; gardens shows the plaza over it.",[275,293,286,302.5]),
e("behind-counters",R,"Behind the counters of rooms 431, 433 and 435 the walkable data has a strip of floor, but it lies on the black stand-in box round the room and the room's model has nothing there. It is marked notfloor, and the picture is empty there. The same boxes reach a little past the room walls, so a thin rim round the rooms is empty too. Draw each room as its model shows it."),
e("room-431-share",R,"Room 431 is 94% visible. The rest is the empty rim of the stand-in box along its walls and two hanging lamps. No part of the room is hidden by a roof.",[252,310,268,326]),
e("embassies-leftovers",C,"In embassies the picture also holds undersides of paving, bases of the palace and cut wall rings outside the target: the slabs at (266-300, 253-275), the dark base at (245-268, 192-222), and everything north of y 250. They are not floor of this layer. Follow gardens there.",[180,130,310,275]),
e("gallery-context",C,"In gallery only the palace's upper floor is the subject: the hall gallery round the stairs, the audience room to the north, and the balcony to the south. The rest is there for context, with roofs and trees still on, and belongs to gardens.",[235,170,277,240]),
e("stair-head",C,"The pale stub with slanting ends at the head of the palace stairs in gardens is the underside of the gallery landing (4), not a wall.",[251,203,261,208]),
e("removed-from-game-map",["reviewer"],"Shapes the game's map draws that the trim takes away in gardens: the upper part of the oval ring wall round the palace (it crosses the walk north and south; its lower part still shows the oval, with gaps at both ways through), the roof of the palace's north block, the roof over the auction counter, the entrance tower's roof in the south and the roof over the Mog House lifts. Each hid floor or the inside of the building. The outer ring, the arc and the free-standing towers are kept."),
e("trees-removed",["cartographer","decorator"],"The garden trees are dropped in gardens so that the planted beds show; small shrubs remain. gallery still shows the trees.")]
json.dump(H,open('out/handoff.json','w'),indent=1)
