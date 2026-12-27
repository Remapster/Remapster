import json
B=lambda *b:{"box":list(b)}
halls=[[207,211,241,236],[271,211,305,236],[207,275,241,300],[271,275,305,300]]
h=[]
for n,b in zip(["nw","ne","sw","se"],halls):
    h.append({"id":f"hall-floor-unrendered-{n}","for":["cartographer","reviewer"],"text":"The middle of this big hall is empty in the pictures. It is real, flat floor at -16.1 yalm that players reach (walkable.floor-L0 has it, the game map draws it), but the game's data has no drawn surface for it, in this map or in the whole zone. Draw the hall as one closed floor from walkable.floor-L0, with no hole. The wall lines that run round the half-round landings at the doors are the edge of the landing's mesh, not walls or drops: leave them out. The hall's own wall is mostly not traced: take it from the walkable floor and the oval ring in the picture.","applies_to":B(*b)})
h+= [
{"id":"hall-pillars","for":["cartographer","reviewer"],"text":"The two grey bars at the north and the two at the south of each of the four halls are the lower parts of leaning ribs (be_room_waku01), which go on down below the floor and out past the walls. They are no floor and no way. The game map does not draw them."},
{"id":"ramp-to-map-1","for":["cartographer","reviewer"],"text":"The winding ramp climbs from the north corridor (-16 yalm) round to 0 yalm and ends, cut straight, at the passage to 177/1. It is open there. It lies beside the north-west hall but does not join it. The trim leaves out bits of overhanging wall along its sides, and the preview has no line on the inner side of its eastern leg, near (251, 203): take that edge from the walkable floor. The short strokes across the bends are no walls.","applies_to":B(218,186,262,208)},
{"id":"upper-level-is-no-floor","for":["cartographer","reviewer"],"text":"The level 1 pieces in the brief are tops of door frames, wall mouldings and wall bulges, not bridges or ledges people walk on. Those of the halls and corridors are marked not floor; the few along the ramp are left uncounted by the trim's target. Nothing of floor-L1 needs drawing."},
{"id":"prison-door-ribs","for":["cartographer"],"text":"The thin curved strokes either side of the neck are parts of the door _4xx (zil_door1a), not walls. The neck is open at the door.","applies_to":B(248,270,264,275)}]
json.dump(h,open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Surveyor's report, 177/8 Ve'Lugannon Palace, round r0

## The cover does not pass

%s

About 31%% of the target cannot show in any trim: the middle of the four big halls, about 335 square map units each. Players stand on that floor, and the game map draws it, but the data has no drawn surface there, in this map or in the whole zone; only the hall's ceiling lies over it. The cover counts such floor as "bare" and leaves it out only where nothing at all lies over it, and here the ceiling does. With the ceiling kept it would count as hidden, with it removed it counts as empty.

I did not mark these halls `notfloor`: that would make the cover pass, but it is real floor. The coordinator or the editors must decide on the gate. Of the floor that can show, the trim shows 97.9%% (0.6777 of 0.6919); the rest is mostly under the overhanging walls of the ramp.

## The trim

One trim, `halls`: no floor people walk on lies over other floor.

- `cut` 2.5 yalm over the floor: ceilings, vaults, door heads and overhanging upper walls. I previewed wall lines at 1.5, 2, 2.3, 2.5 and 3 yalm. Below 2.5 lines go missing on the ramp and round the central chamber, and stray triangles appear; 3 hides twice as much floor (3.0%% of the target against 1.4%%).
- `notfloor` for tops of door frames, wall mouldings and wall bulges south of the ramp, 3 to 7 yalm over the floor. It takes about 346 square map units out of the count, most of it steep wall the data lists as floor.

## Feedback and findings

None on this map.

## Unsure

- Whether the game shows the hall floors with an effect the data here does not hold. I only know that no mesh is there.
- The notfloor band goes by height, from 3 yalm over the floor. I checked it at a few points and in the cover picture, not at every ledge.
- The wall lines are weak round the halls and on the inner side of the ramp's eastern leg. handoff.json says what to use instead.
""" % ("`"+[l for l in open("scratch/c.txt") if l.startswith("halls |")][0].strip()+"`\n\n(columns: trim, target, bare, visible, hidden, empty, outside, unreached)"))
