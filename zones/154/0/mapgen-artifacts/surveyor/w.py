import json
def h(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
c,r,d="cartographer","reviewer","decorator"
H=[
h("natural-walls",[c,r],"The whole map is a cave of moss, grass and rock; I saw no laid floor. The wall preview gives every line the class rm-s-wall_built. By the ground they are natural, rm-s-wall, and the floor is rm-f-floor_field. No trim setting changes that class.",[176,144,356,325]),
h("north-pond",[c,d,r],"The dark area at the north end of this chamber is a basin, its bed about 2 to 4 yalms under the bank. The game map fills it green and outlines it, so it reads as a pond. The data has no water surface there, so the pictures show the bare bed, and no walkable floor. The shore line in the wall lines follows its south bank. A small hole in the picture at (227, 212) is where the cut opened the rock behind it.",[216,213,234,224]),
h("tunnel-mouth",[c,r],"The northeast tunnel runs open into the round chamber. The walkable floor has a gap here because the data flags about 27 square yalms as water, but the pictures show mossy ground in a dip and no water, and the game map shows none. I take it as floor that joins the two pieces: no wall across. This rests on the look of the ground, not on the data.",[313,221,322,229]),
h("northeast-tunnel",[c,r],"The game map does not draw this tunnel. The data has it as walkable floor, and it leads to the exit to The Sanctuary of Zi'Tah, so the trim shows it.",[282,144,356,224]),
h("south-hook",[c,r],"The side chamber ends in a small hook to the east. The game map draws it, but the ground in it rises steeply and is not walkable floor in the data.",[227,266,232,271]),
h("high-openings",[c,r],"The two patches the brief lists as floor no path reaches are at height 12 to 16, high in the wall of the round chamber, whose floor is near -7. One was looked at in 3D: an opening in the rock. The cut removes them. They are no floor to draw.",[287,221,321,259]),
h("removed-shapes",[r],"The cut removes the rock ceiling, the branches and hanging roots under it and the high openings round the chamber. The game map draws none of these.",[176,144,356,325]),
]
json.dump(H,open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Survey of 154/0, Dragon's Aery, round r0

## Trims

One trim, `cave`. The map has one level and no rooms, and no floor lies over other floor. Its one operation cuts everything more than 3 yalms over the floor: the rock ceiling, with the branches and roots under it.

The cover passes: 99.4% of the floor shows. The rest is thin strips at the foot of leaning walls. "Floor no picture shows" names no patch. It counts two patches nobody reaches, which I take to be the high openings in the wall of the round chamber.

The tracing settings are the defaults. The wall preview follows the tunnels and chambers, and the tunnel mouths are open.

## Remarks and findings

None in this round.

## Unsure

- **North pond.** The game map fills this area green. The data has no water there, so calling it a pond rests on the game map and on the dark basin in the pictures.
- **Mouth of the northeast tunnel.** The data flags a small patch as water, which splits the walkable floor. It looks like plain ground, so I tell the cartographer to join the floor.
- **High openings.** I looked at one of the two in 3D. The other I judge by its same height and size.
- **Line class.** All preview lines come out as built, though the cave is natural. The cartographer has to change the class.
""")
