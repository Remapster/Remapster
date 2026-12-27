import json
h={e['id']:e for e in json.load(open('out/handoff.json'))}
h['open-pits'].update(meant=True,text="The four open drops are marked as holes (W-11) and compose fills them: north hall, west hall, the room at (1056,864) and the room at (864,1056). In 3D each has a low parapet and, below, the laid floor of a room of another map of the zone. That people walk that floor is my reading of the picture; this folder has no walkable data of the other maps. If they do not, the mark is data-pit. The outer line is the far wall, as on the game map. Ways to other maps that the reach check names inside them are floor of those maps.")
h['floor-hole']['text']="The small square is a real hole in the floor, where people drop down; no pillar. It is marked as a hole and gets no red arrow (W-11)."
h['lift-circle'].update(meant=True,text="The circle is the shaft of lift @093, marked as a pit (W-12, which names this shaft), so compose fills it brown. At this level only a balcony stands in it, along the south wall, reached from the south room; its north edge is the parapet. The game map fills the whole circle. The ways to 9/0, 9/5 and 9/7 the reach check names inside it are the lift and floor of the other maps. No platform is drawn: no picture shows one at this level. The label \"Elevator\" (E-10) is the decorator's to place.")
h['north-west-room-closed'].update(meant=True)
h['north-west-room-closed']['text']="The brief lists a way to 9/7 at (960,864). Seen in 3D from both sides, an unbroken wall stands there: on the far side is a door frame with the wall behind it. The game map draws it closed too. So the wall is closed, and the strip of floor behind it is left out."
h['stairs-seen']={"id":"stairs-seen","for":["decorator"],"applies_to":{"box":[851,890,1350,1165]},"text":"Steps for the decorator (F-08): the staircase of the east hall, lower flight about (1113..1130, 1016..1032) climbing west, then the upper flight north along the west wall (1094..1108, 979..1002) and east (1108..1132, 965..979). The brief also calls two passages stepped: the north-west one, about (851..877, 900..950), climbing north, and the way to Beaucedine Glacier, about x 1229 to 1350, climbing east. The floor there is plain."}
h['tone-points']['text']+=" Tried again on 2026-12-27 without these points: the staircase then has the same colour as the hall, which is what F001 was about."
json.dump(list(h.values()),open('out/handoff.json','w'),indent=1)
r=open('out/report.md').read()
new="""# Pso'Xja 9/6

# Run of 2026-12-27, round 0 (style guide of today)

No remarks and no findings. Changed for the ticket:
- Holes (W-11): the open drops in the north hall, the west hall, the room at (1056,864) and the room at (864,1056) are marked as holes and are filled now. The small square hole at (1056,1184) had its mark already.
- Pit (W-12): the open part of the lift shaft is one closed line with the pit mark. The balcony along its south wall stays floor.
- The styles inside the drawing are those of today's tokens.

Checked and left: straight built walls, doorways at their true width, the opening at the south end of the east hall (as wide as the walkable floor), the ends of the two ways that run on, the closed west wall of the north-west room, the tone points (F001).

Not mine: the label "Elevator", stairs and the exit's label are the decorator's.

Unsure:
- The four large drops have a parapet. I marked them as holes because laid floor of another map lies below; I could not check that people walk it, or that they can get over the parapet. Otherwise they are pits.
- No lift platform is drawn, as no picture shows one at this level.

The rounds below are from the run of 2026-12-22.
"""
r=r.replace("# Pso'Xja 9/6\n",new,1)
open('out/report.md','w').write(r)
