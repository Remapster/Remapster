import json
A=["cartographer","reviewer"]
def h(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
json.dump([
h("aqueduct-gap",A,"The game map draws a round tower on the aqueduct at about (277, 263) and the aqueduct running on over the esplanade, there with dashed lines. The trims remove the tower and the aqueduct between y 254 and 303, because walkable floor lies under them: the court at (261-280, 271-285), the terrace at (278-285, 259-267) and the esplanade. Take the tower and the crossing from the game map. North and south of that gap the aqueduct is whole in the pictures.",[268,254,286,303]),
h("roofs-removed",["reviewer"],"The trims remove the roofs and upper walls of the houses in the walkable town, among them the domed roof of the Celennia Memorial Library at (196, 322) and the roofs of the two coalition halls. The game map fills these buildings. The library's round outline still shows on the ground.",[178,147,362,366]),
h("halls-one-storey",A,"The data lists levels 1 and 2 inside the two coalition halls (heights 6.7 to 16.2). These are roof tiles, wall tops and the upper side of the ground floor's ceiling: no stair leads up. They are marked as not floor. Draw one storey in each hall. The southern half of each hall is a stone store room at 0.7, with a door to the northern room.",[184,225,213,300]),
h("waterway",A,"The way to Rala Waterways goes down along the quay (174-178, 196-228) and then east under the street at height -8.1. The street trim shows the street over it, the waterway trim shows the way itself; nothing else differs. The street runs over it as plain floor.",[174,195,184,229]),
h("quay-parapet",["cartographer"],"The parapet between the street and the quay stairs is cut to a ragged edge in the pictures, because the floor beside it falls to -8. In the zone it is one straight wall along x 178.",[177,203,179,230]),
h("scouts-room",A,"Room 590 shows 94.7% of its reached floor: the rest is the tops of shelves and a strip under the wall between it and the store room. The room is whole to the eye.",[186,282,206,290]),
h("white-patches",["cartographer"],"White patches in the town are the footprints of houses: the zone has no ground under them. The black square at (262, 263) is there untrimmed as well, and no walkable floor lies on it.",[187,184,335,315]),
],open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Eastern Adoulin (257/0), survey, round r0

## Trims

- **street**: the streets, the bridge, the esplanade and the ground floor of the two coalition halls. Everything more than 3 yalms over the floor is cut, in four boxes that hold the walkable town. Outside them nothing is removed, so the aqueduct, the cliffs and the castle ground stay whole.
- **waterway**: the same, with the street opened over the short way to Rala Waterways, which runs under it at -8.1.

Levels 1 and 2 of the data in the two coalition halls are roof tiles, wall tops and the upper side of a ceiling. They are marked as not floor (930 square map units in all).

## Cover

Passed: street 99.9%, waterway 99.9%, all floor 99.9%. Room 589 shows whole, room 590 at 94.7% (shelf tops and a strip under a wall).
The patches under "Floor no picture shows" are places nobody reaches: roofs, ledges and the channel inside the aqueduct.

## Remarks and findings

None this round.

## Unsure

- The data says players reach the floor in the roofs of the halls. I saw no stair in either and took it as an error in the data.
- The tower and the piece of aqueduct over the esplanade are on the game map but not in the pictures, since walkable floor lies under them.
- I do not know what the black square at (262, 263) is. It is in the zone itself, not made by a trim.
""")
