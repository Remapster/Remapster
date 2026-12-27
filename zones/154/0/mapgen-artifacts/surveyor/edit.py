import json
p='out/handoff.json'; h=json.load(open(p)); d={x['id']:x for x in h}
d['north-pond']['text']=("The dark area at the north end of this chamber is a basin. Its bed falls from the bank at about 2.6 yalms to -2.4 at the north wall. The game map fills it green and outlines it, so it reads as a pond, not as a hole or pit. The black patch at (225, 215) in the pictures is dark ground with a bed under it, no shaft. The data flags the basin as water but has no water surface, so the pictures show the bare bed. The brief lists part of it as floor nobody walks (floor.0.4c80801c): that is this bed, no floor to draw. The shore line in the wall lines follows its south bank. A small hole in the picture at (227, 212) is where the cut opened the rock behind it.")
d['north-pond']['applies_to']['box']=[215,212,234,224]
d['tunnel-mouth']['text']=("The northeast tunnel runs open into the round chamber. The walkable floor has a gap here because the data flags about 27 square yalms as water, but the pictures show mossy ground in a dip and no water, and the game map shows none. The ground runs on through the dip, from -7.3 in the tunnel to -8.5 at the bottom and -6.5 in the chamber. I take it as floor that joins the two pieces: no wall and no ledge across, no pit. This rests on the look of the ground, not on the data.")
d['high-openings']['text']=("At least four openings lie high in the wall of the round chamber, at height 7 to 16 over a floor near -7. The brief and the cover list them as floor no path reaches. Seen in 3D they are dark holes in the rock, two in the west and two in the east. The cut removes them. They are no floor, and no holes or pits in the floor either: draw nothing.")
d['high-openings']['applies_to']['box']=[280,221,328,260]
new=[{"id":"west-bank","for":["cartographer","reviewer"],"applies_to":{"box":[289,248,294,256]},"text":"Where the west tunnel enters the round chamber the ground falls about 1.5 yalms, from -6.2 to -7.7, over a short steep bank. The data has it as walkable, both ways, so I take the mouth as open: no wall and no one-way arrow across. The wall preview has no line there."},
{"id":"root-stubs","for":["cartographer"],"applies_to":{"box":[216,245,308,260]},"text":"The short brown or green sticks outside the walls, near (218, 246), (228, 247), (230, 259) and (306, 258), are roots or branches the cut left standing. They are no ground: draw no wall round them."},
{"id":"past-the-exits","for":["cartographer","reviewer"],"applies_to":{"box":[176,144,356,325]},"text":"The pictures and the walkable floor run on past both zone lines: in the south from (192, 306) to the data's edge at (176, 320), in the northeast from (337, 160) to (352, 144). The game map stops near (194, 318) in the south and does not draw the northeast at all. How far to draw follows E-02, not the edge of the picture."}]
h=[x for x in h if x['id'] not in {n['id'] for n in new}]+new
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Survey of 154/0, Dragon's Aery, round r0

## Trims

One trim, `cave`, unchanged from the last run. The map has one level and no rooms, and no floor lies over other floor. Its one operation cuts everything more than 3 yalms over the floor: the rock ceiling, with the branches and roots under it.

The ticket asks for the style guide of today. I checked the trim against it and found nothing to change: what the ticket names is drawn by the later roles. The handoff now says more about it.

The cover passes: 99.4% of the floor shows. The rest is thin strips at the foot of leaning walls. "Floor no picture shows" counts two patches nobody reaches. Both are high openings in the wall of the round chamber, no floor.

The tracing settings are the defaults. The wall preview follows the tunnels and chambers, and the tunnel mouths are open.

## For the points of the ticket

- **Holes and pits.** I found none in the floor. The dark basin in the north is the pond of the game map (`north-pond`), the dip at the northeast tunnel mouth is floor (`tunnel-mouth`), and the dark holes round the chamber are high in its wall (`high-openings`).
- **Walls and floors.** All natural (`natural-walls`). New: a low bank at the west mouth of the round chamber (`west-bank`), and stray roots in the pictures (`root-stubs`).
- **Exits.** The pictures run on past both zone lines (`past-the-exits`).

## Remarks and findings

None in this round.

## Unsure

- **North pond.** The data flags water but has no water surface. That it is a pond rests on the green of the game map and on the basin.
- **Mouth of the northeast tunnel.** The data flags a small patch as water, which splits the walkable floor. It looks like plain ground, so I tell the cartographer to join the floor.
- **West bank.** It is about 1.5 yalms high and steep. The data has it as walkable, and I leave it open; I could not test it in the game.
- **Line class.** The preview gives all lines as built, though the cave is natural. The cartographer has to set the class.
""")
