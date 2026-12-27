import json
json.dump([
{"id":"F005","reply":"fixed","text":"The four basins now have the class rm-f-pond, as on 178/2 and 178/5. Their shapes are unchanged.","changed":["water-alcove-nw","water-alcove-sw","water-alcove-ne","water-alcove-se"]},
{"id":"F006","reply":"fixed","text":"The four platform shapes are taken out. The floor shows inside the cartographer's new ledges (ledge-1, ledge-2), and nothing of mine lies on them.","changed":["platform-north","platform-north-ramp","platform-south","platform-south-ramp"]}],open("out/replies.json","w"),indent=1)
p="out/handoff.json"; h=json.load(open(p))
for e in h:
    if e["id"]=="alcove-water": e["text"]="The four corner alcoves are filled as ponds (F005): the data flags water in them and the game map fills them with a grey-green of its own. The 3D view shows only a dark floor, no surface. They have the shape and lines of the floorplan; no second edge is drawn."
json.dump(h,open(p,"w"),indent=1)
open("out/report.md","w").write("""# Decorator, 178/15 The Shrine of Ru'Avitau, r3

## This round
- **F005**, fixed: the four corner basins have the pond colour, as on 178/2 and 178/5.
- **F006**, fixed: my shapes for the two warp platforms are gone. The cartographer now draws them as ledges, with the floor showing inside.
- There were no remarks.

## Drawn
- **Water:** the four corner alcoves of the two halls, as ponds, within the cartographer's outlines.
- **Ramp foot:** one faint line at the west of the spiral room, as on the game map.
- **Label:** The Celestial Nexus, above the end of the low way. The game map prints no other name but the title.

## Not drawn
- **Stairs:** the texture shows no treads on the spiral ramp or the platform ramps, so they are ramps.
- **Honeycomb floor** round the platforms: the game map leaves it out.
- **One-way arrow** at the inner edge of the spiral ramp: nothing in the data says that people can drop down there.

## Unsure of
- **Alcoves:** the data and the game map speak for water, the 3D view shows only a dark floor.
- **Ramp foot:** the line can go if it reads as a step.
- **Spiral ramp:** if people can drop from its edge to the low floor, it needs the one-way arrow.
""")
