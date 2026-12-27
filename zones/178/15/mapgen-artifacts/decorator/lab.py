import json
p="out/labels.json"; d=json.load(open(p)); l=d["labels"][0]
l["label"].update(align="center",offset=[-90,-108],wrap=480)
l["arrow"]={"angle":-115,"gap":27,"length":44}
l["note"]="exits: the exit label compose generates (rid:z4ye>z511); moved from east of the exit, where it lay over the north round room and the east hall, to the free paper above the end of the low way; one line"
json.dump(d,open(p,"w"),indent=2)
json.dump([
 {"id":"alcove-water","for":["reviewer"],"text":"The four corner alcoves are filled as water: the data flags water in them and the game map fills them with a grey-green of its own, close to the water class. The 3D view shows only a dark floor, no surface. They have the shape and lines of the floorplan; no second edge is drawn.","applies_to":{"box":[680,872,1368,1304]}},
 {"id":"ramp-foot-line","for":["reviewer","cartographer"],"text":"The faint line at the west of the spiral room marks the foot of the ramp, as the game map does. It is no wall and no drop: people walk over it.","applies_to":{"box":[964,1084,1008,1092]}},
 {"id":"nexus-arrow","for":["reviewer"],"text":"The arrow of The Celestial Nexus points up to its label, not east along the way, as the north round room lies directly past the end of the low way. An arrow to the east would lie on that room, which does not lead to the exit.","applies_to":{"box":[960,770,1060,914]}}
],open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Decorator, 178/15 The Shrine of Ru'Avitau, r0

There were no remarks and no findings.

## Drawn
- **Water:** the four corner alcoves of the two halls, within the cartographer's outlines.
- **Landmarks:** the raised platform in each round room, a circle with a small square as on the game map. Place and size come from the data. The square is the short ramp up to it. Both have the paper colour, as the game map does not fill them with gold.
- **Ramp foot:** one faint line at the west of the spiral room, as on the game map.
- **Label:** The Celestial Nexus, above the end of the low way. The game map prints no other name but the title.

## Not drawn
- **Stairs:** the texture shows no treads on the spiral ramp or the platform ramps, so they are ramps.
- **Honeycomb floor** round the platforms: the game map leaves it out.
- **One-way arrow** at the inner edge of the spiral ramp: nothing in the data says that people can drop down there.

## Unsure of
- **Alcoves:** the data and the game map speak for water, the 3D view shows only a dark floor. I chose the plain water class, which is closest to the game map's colour; the pond class is the other choice.
- **Ramp foot:** the line can go if it reads as a step.
- **Spiral ramp:** if people can drop from its edge to the low floor, it needs the one-way arrow.
""")
