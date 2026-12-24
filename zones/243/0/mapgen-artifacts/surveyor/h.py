import json
C=["cartographer"];R=["reviewer"];CR=C+R
def e(i,f,t,b=None):
    d={"id":i,"for":f,"text":t}
    if b:d["applies_to"]={"box":b}
    return d
h=[
e("two-trims",CR,"plaza is the main picture: the plaza at 0, its courts at -9, the audience hall's upper floor at 5 and the palace. below shows what lies under it: the six embassy rooms at -9 and the hall's lower floor at -2. Outside those places both trims show the same ground. White gaps round the embassy rooms in below are where the plaza was cut, not holes in the street."),
e("sunk-embassies",CR,"Rooms 431 to 436 and the three back passages between them lie about 9 yalms under the flat plaza. Take their outlines from below; their walls are no walls on the plaza. The plaza wall lines show some of their edges.",[221,263,291,326]),
e("way-under-bridge",CR,"The plaza crosses a walkway here as an arched bridge (top 0 to 2.6). The way under it, at -9, joins the sunk court to the lift side in the east. below shows it.",[276,294,286,302]),
e("hall-two-floors",CR,"The audience hall has a gallery and throne room at 5 to 8 (plaza) over a floor at -2 (below). The way to the palace runs under the throne room.",[243,176,269,236]),
e("black-boxes",CR,"Black boxes (meshes dammy_01 to dammy_11) stood round the rooms and hid their floors; they are dropped. Three strips of about 30 to 39 square map units beside rooms 431, 433 and 435 had only such a box as floor. The cover lists them as shown nowhere: at (1046,1295), (894,1194) and (1156,1130) px. They lie outside the drawn walls of the rooms: draw no floor there."),
e("room-431-433-door",CR,"Rooms 431 (94%) and 433 (94%) are not fully visible, mainly because the low arch of the entrance covers the floor at the door. The room goes on to its door.",[223,289,268,324]),
e("ring-over-ways",CR,"The game map draws the oval ring round the hall whole. The trims cut it where it passes over the way at the north (v 176 to 186) and south (v 229 to 239), and cut its top deck, as floor lies under it. Its sides stand.",[216,174,296,240]),
e("palace-roof",R,"The roofs of the palace, the hall and rooms 438 and 439 are removed, as floor lies under them. The game map fills the palace and those two rooms with gold.",[225,138,288,212]),
e("exit-hall-roof",CR,"The roof over the exit to Upper Jeuno is removed because floor lies under it. Its outer edge stands, as the game map draws the box.",[247,336,266,357]),
e("auction-roof",R,"The auction house roof is removed: it covers the counter and the floor.",[186,247,204,278]),
e("trees",CR,"Trees and shrubs are dropped so that the planted beds show. The beds are planters."),
e("kept-scenery",CR,"The outer ring, the arc and the free-standing platforms are kept whole, as the game map draws them. Nobody walks on them. In the wall preview of plaza some of them have few or no lines: take their outline from the picture."),
]
json.dump(h,open('out/handoff.json','w'),indent=1)
