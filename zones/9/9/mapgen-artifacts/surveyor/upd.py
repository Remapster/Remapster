import json
p='out/handoff.json'
h=json.load(open(p))
d={x['id']:x for x in h}
d['southwest-wing-missing']['text']+=" By the style guide of today: F-04 draws no floor where the data has none, except the way past an exit or passage, and E-02 draws that way as far as the game map does. I read the wing as such a way past the open arch, so it may stay; the cartographer and the reviewer decide."
d['open-arch-west']['text']="The south room's west side is an open archway, v 293 to 299, where the geometry simply ends at u 256. It is no wall, though the traced line closes it: leave it open (E-01, floor that ends at the data's edge). The game map continues through it into the double room. The brief lists no exit here."
d['hall-step']['text']="The ring inside the round hall, about 10 map units in radius, is a step of about 0.3 yalm down to the middle of the floor. The square and long rooms have the same low step near their walls. All of it is walked over: no wall, no ledge, no hole or pit, and too low for a tone of its own (H-04)."
d['upper-pieces-no-floor']['text']="Narrow ledges of the wall mouldings (4 to 6 yalms), tops of the door columns (14) and the cornice of the dome (18 to 19.5) are marked notfloor in the trim: draw no bars, walkways or ledges for them. The cover lists four of them as reached by the data; they are strips high on the walls."
d['removed-shapes']['text']=d['removed-shapes']['text'].replace("game's map","game map")
h.append({"id":"one-flat-laid-floor","for":["cartographer","decorator","reviewer"],"applies_to":{"box":[209,209,303,303]},
"text":"All walkable floor in the data is one level, -0.25 to 0.05 yalms, and laid stone between built walls. In the height picture there is no hole, pit, drop, stairway or water, so the ticket's holes and pits have nothing to apply to here. The data keeps no room apart: the square and long rooms are halls, floor with walls (R-02)."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Pso'Xja 9/9: trim

## Trim

One trim, `halls`, unchanged from the last run. The place has one floor at about 0 yalms: a round hall, four arms, square and long rooms and three looping corridors. No floor lies over another.

- `cut` 3 yalms over the floor: takes off ceilings and dome.
- `notfloor`, 3.7 to 20 yalms: wall mouldings, column tops and the dome's cornice. They are thin strips high on the walls.

Cover: passed, 100% of the target. The wall preview has 26 lines, with the default settings.

## The regeneration ticket

I compared the trim with the style guide of today and changed nothing in it: it hides no walkable floor and removes no shape the game map draws. The walls, floors, exits and labels themselves are for the later roles. In `handoff.json` I added what the new rules mean here:

- Holes and pits: the height picture shows none. The floor lies between -0.25 and 0.05 yalms; the ring in the round hall and the low steps in the rooms are about 0.3 yalm.
- The floor is laid stone throughout, and the chambers are halls, not rooms (R-02).
- The arch on the south room's west side stays open (E-01).

## Remarks and findings

None for the surveyor.

## Unsure

- The south-west double room and the corridor to Beaucedine Glacier are on the game map but not in this map's data. F-04 draws no floor without data, except the way past an exit or passage; E-02 draws that as far as the game map does. I read the wing as such a way, but a double room is more than the rule plainly means. The cartographer and the reviewer decide, or an editor.
- A wing of the same shape stands beside the round hall at (160, 384), an offset of (-96, +128). That the game map joins the two copies is my reading, from the matching shape.
- The data counts the high ledges as reached. That nobody gets up there is judged from their height and narrowness; I did not test each one.
""")
