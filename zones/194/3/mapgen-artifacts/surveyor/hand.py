import json
C,R,D="cartographer","reviewer","decorator"
h=[
("stair-crossing",[C,R],"The stairs from the entrance (stairway trim) lie over the ring's east side, the corridor east of it and the room at I-8. They come down from 32 yalm in the north, turn west over the room at about 22 yalm and reach the ring's west side at 0. They do not touch the east side or the room below: no opening there from the stairs. The game map draws both as one level.",[273,259,298,266]),
("stair-walls",[C],"The stairway trim has wall lines only at the entrance hall and in fragments along the stairs: the slope defeats the tracer, and no tracing setting changed that. The walls are straight and unbroken on both sides: u 294.4 and 297.6 from the hall down to v 262, then v 262.4 and 265.6 west to the ring's west side (u 251). The outer corner of the turn is rounded.",[251,233,298,266]),
("device-platforms",[C,D,R],"Six magic devices, one in each corner of the ring and one in each of the north and south chambers. Each is a stone platform 2.5 yalm high with a flight of steps up its front and a small round stone on top. The brief lists P86 to P91 as bars that cross the floor: they are not, they are the tops of these stones. Do not draw bars from wall to wall. The platform tops are floor.",[245,228,283,300]),
("pillars",[C,R],"Eight square pillars, 2.4 map units wide, stand in the middle of the ring's four sides and go up to the ceiling. The walkable floor has no hole there, but they are solid.",[246,246,282,282]),
("round-room",[C,D,R],"The round room has a hollow stone dome in its middle, about 3 yalm high, with six round stones about its foot, and four small holes in the floor around it. The masonry hanging from the vault above is cut away. P19 and P21 in the brief are the dome's top and that masonry, no upper floor.",[307,259,317,269]),
("false-walls",[C,R],"Doors _5e1, _5e2 and _5e3 are false walls, flush with the masonry of the ring: the way to the north chamber, to the south chamber and from the ring east to the room at I-8. In the trims the ways are open there.",[262,244,284,284]),
("not-on-game-map",[R],"The game map does not draw the north and south chambers, the round room or the wide cross hall at the top of the stairs. All four are floor in the data and show in the trims.",[260,228,317,300]),
("exit-on-stairs",[C,D,R],"The zone line to East Sarutabaruta lies on the north stairs, at (296, 251.5), not at their top. The stairs and the cross hall north of it are past the line. The game map draws the stairs up to about v 232 and starts its arrow there. I cannot tell from the data whether players ever stand in the cross hall.",[288,230,304,256]),
("removed-shapes",[R],"The ruins trim cuts the stairs where they lie over the ring's east side and the room at I-8, which the game map draws as one bar: the stairway trim shows them whole. No other shape of the game map is removed.",[277,259,298,266])]
json.dump([{"id":i,"for":f,"text":t,"applies_to":{"box":b}} for i,f,t,b in h],open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Survey of 194/3, Outer Horutoto Ruins, round r0

## The trims

- **stairway**: the way in from East Sarutabaruta, from the cross hall down the long stairs to the ring's west side. Vaults are cut 3 yalm over the floor, and the halls below are dropped. 98.9% of its target shows.
- **ruins**: the ring, the north and south chambers, the corridor east under the stairs, the room at I-8 and the round room. The same cut takes the vaults, and the stairs where they lie over this floor. 98.9% of its target shows.

The cover passes: 98.6% of all floor shows, and no patch of 20 square map units or more is missing.

## What does not count as floor, and why

- Wall cornices 4 yalm up, the tops of the round stones on the magic devices, and the masonry hanging in the round room: nobody gets there.
- The ground sealed inside the six solid device platforms and the dome, 25 square map units. **The cover passes only because of this**: with it counted, all floor stood at 96.8%. The platforms' own tops are floor and show. The style guide does not name this case, so the reviewer should judge it. Dropping the platforms instead would lose the floor on them.

## Remarks and findings

None were given.

## Unsure

- Whether players can stand in the cross hall north of the zone line (`exit-on-stairs`).
- Whether the parts the game map leaves out should all be drawn (`not-on-game-map`). I show them, as the style guide asks for all floor.
- The stairs have almost no traced wall lines (`stair-walls`). Seven cut heights and five tracing settings gave no usable gain, so none is saved.
""")
json.load(open("out/trim.json"))
