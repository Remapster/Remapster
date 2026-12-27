import json
sp=["stairs.spiral-%d"%i for i in range(1,36)]
pl=["stairs.platform-%s-%d"%(n,i) for n in("north","south") for i in range(1,5)]
json.dump([
{"id":"F010","reply":"fixed","text":"The 3D view shows treads and risers, so the spiral way is a stairway. It now has 35 rm-s-stair lines from the middle ring to the outer wall, from ramp-foot at the west round the south and east up to ledge-tec311, evenly turned, 5 px apart at the middle of the way. ramp-foot stays as the line of the lowest step, as on the game map. The real steps are not counted one by one. I cannot see stairs-spiral of 178/1 from this folder, so I went by your description.","changed":sp},
{"id":"F009","reply":"fixed","text":"Each flight up to a warp platform has four rm-s-stair lines, 4 px apart, between the two sides of its ledge. Close 3D views show the steps at both. The ledges are untouched and no line closes the foot.","changed":pl}],open("out/replies.json","w"),indent=1)
p="out/handoff.json"; h=json.load(open(p))
for e in h:
    if e["id"]=="ramp-foot-line": e["text"]="The line at the west of the spiral room marks the lowest step of the spiral stairs (ramp-foot), a little stronger than the stair lines, as the game map draws it. It is no wall and no drop: people walk over it."
json.dump(h,open(p,"w"),indent=1)
open("out/report.md","w").write("""# Decorator, 178/15 The Shrine of Ru'Avitau, r4

## This round
- **F010**, fixed: the spiral way has stair lines all the way round, from its foot at the west to the line at the north.
- **F009**, fixed: four stair lines on the way up to each warp platform.
- My earlier rounds called both plain ramps, because the texture from above shows no treads. Close 3D views do show steps, so that was wrong.
- There were no remarks.

## Drawn
- **Water:** the four corner alcoves of the two halls, as ponds, within the cartographer's outlines.
- **Stairs:** the spiral way and the two flights up to the warp platforms. The lines stand for the steps; they are not a count of them.
- **Foot of the spiral:** one line at the west, a little stronger than the stair lines, as on the game map.
- **Label:** The Celestial Nexus, above the end of the low way. The game map prints no other name but the title.

## Not drawn
- **Honeycomb floor** round the platforms: the game map leaves it out.
- **One-way arrow** at the inner edge of the spiral stairs: nothing in the data says that people can drop down there.

## Unsure of
- **Alcoves:** the data and the game map speak for water, the 3D view shows only a dark floor.
- **Match with 178/1, 178/3 and 178/4:** I cannot see those maps from here, so the spacing follows the findings' description.
- **Spiral stairs:** if people can drop from their edge to the low floor, they need the one-way arrow.
""")
