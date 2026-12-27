import json
C="cartographer";R="reviewer"
def h(i,f,t,b=None):
    d={"id":i,"for":f,"text":t}
    if b: d["applies_to"]={"box":b}
    return d
json.dump([
 h("three-trims",[C,R],"Draw the map from the trim main. below shows only the corridor floor under the four bridges and the ring deep in the north tower; gallery shows only the ledges 16 yalm up in the north and south halls. In below and gallery ignore everything else: tower rings, tower arms and the exit corridor are large objects left over there, and their wall lines are not wanted."),
 h("bridges-west",[C,R],"Two bridges at 6 yalm run north to south over the corridor crossings at (224, 272) and (224, 288); the corridor at 0 runs east to west under them. The game map draws plain crossings.",[219,267,229,293]),
 h("bridges-east",[C,R],"Two bridges at 6 yalm run north to south over the corridor crossings at (288, 272) and (288, 288); the corridor at 0 runs east to west under them. The game map draws plain crossings.",[283,267,293,293]),
 h("north-tower-ring",[C,R],"The north tower has two rings of floor in the data: one at 0, level with its corridor and shown in main, and one 16 yalm below it, shown in below. The brief calls the lower one level 0 and the upper one level 1 (P2). Draw the ring at 0, as in the other towers. The lower ring has nearly the same outline; I found no way down to it other than the open shaft.",[247,135,265,153]),
 h("tower-shafts",[C,R],"The middle of each tower ring, and of the ring at the map's centre, is an open shaft. The dark lattice pieces in it are loose plates, no floor."),
 h("hall-galleries",[C,R],"Ledges 16 yalm up run round the north hall (box 250 215 262 249) and the south hall (box 250 295 262 329). The data counts them as reached, but I saw no stairs to them, and the game map does not draw them. They have the trim gallery so that no floor is lost; the hall floor below is what the game map shows."),
 h("arches-removed",[R],"Marked as no floor: the arches between the hall columns (6 to 15 yalm up) and the crossed ribs under the ceilings of the round corridor rooms. The game map draws neither."),
 h("tower-arms",[C,R],"The game map draws an arm with a round end on two opposite sides of each tower. The data for this map has it on one side only: north tower west, west tower south, east tower north, both southern towers east. Nothing was trimmed away on the other sides; they end at a door.")
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Surveyor's report, map 35/1, round r0

Cover passes: main 99.0%, below 99.8%, gallery 100%, all floor 98.1%. No patch of 20 square map units or more is missing from every picture.

## Trims

- **main**: the whole map as people walk it. Everything more than 1.5 yalm over the floor is cut; at 3 yalm the leaning walls still hid the floor's edges (96.4%). The four bridges over the corridor crossings are kept, and the north tower shows its ring at 0, not the one 16 yalm below.
- **below**: the corridor floor under the four bridges, and the lower ring of the north tower.
- **gallery**: ledges 16 yalm up round the north and south halls.

Marked as no floor: arches between the hall columns, and crossed ribs under the ceilings of the round corridor rooms.

## Remarks and findings

None this round.

## Unsure

- Whether players can reach the ledges in the halls. The data says so; I saw no stairs, and the game map leaves them out.
- Whether players can reach the lower ring of the north tower. Only this tower has such a ring in the floor data.
- The game map draws two arms on each tower, the data has one.
- below and gallery still show some large objects that are not their subject, and wall lines on them (handoff `three-trims`).
""")
