import json
b=lambda *a:{"box":list(a)}
D=["decorator","reviewer"]
H=[
("one-way-north",D,"The line across the tunnel mouth is a ledge: the tunnel to 160/6 is some 9 yalms higher than the hall. People drop down into the hall and cannot climb back. It needs a red arrow from the tunnel into the hall. The game map does not show this tunnel.",b(1112,1285,1152,1315)),
("one-way-west",D,"As at one-way-north: ledge at the mouth of the tunnel to 160/4, red arrow from the tunnel into the hall.",b(770,1372,808,1402)),
("one-way-south",D,"As at one-way-north: ledge at the mouth of the tunnel to 160/3, red arrow from the tunnel into the hall.",b(898,1500,936,1530)),
("northwest-unreached",D,"The zone line z4g8 fills the tunnel from wall to wall at x 496, so people leave the map there. The tunnel and round chamber west of it are drawn with paler lines on purpose (data-unreached, F-03). At y 448 the zone's data ends: the way is open there and is no exit.",b(336,444,498,560)),
("exit-label",["decorator"],"The label and arrow of exit z4g8 start on top of the unreached round chamber. They need a spot clear of its walls.",b(336,444,520,560)),
("gate",D,"The narrow opening is the wooden gate _4g0, with its true width. The game map ends south of it.",b(618,580,662,608)),
("pillars",D,"The eight small outlines are rock pillars with a way between and around them. The game map leaves them out. They are no holes. A stone lantern tower stands in the middle, at about (1476, 1597): a landmark would help there.",b(1412,1540,1532,1660)),
("standing-stones",D,"The standing stones and lanterns in the halls have no walls, as they are small objects on the floor. The remaining drops in svgq finish are these. The largest groups stand near (950, 945), (950, 1348), (962, 1458) and (1130, 1445), and four lantern posts south of the gate, near (640, 628).",b(600,600,1240,1620)),
]
json.dump([dict(id=i,**{"for":f},text=t,applies_to=a) for i,f,t,a in H],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Den of Rancor, map 160/2: cartographer, r0

There were no findings and no feedback.

## Drawn
- The whole cave as natural ground with uneven walls: rock floor and rock walls everywhere, no laid floor.
- The wall lines follow the traced ones with fewer points. The gaps the surveyor named (missing-sides) are closed along the edge of the floor.
- Three high tunnels (to 160/6, 160/4 and 160/3) that the game map leaves out, each with a ledge at its mouth.
- The gate _4g0 with its true width, and the tunnel and round chamber northwest of it, which the game map leaves out.
- Four passages open, with a short way past each.

## Left out on purpose
- Standing stones, lanterns, cloths and timbers: things on or over the floor.
- The upper-level pieces of the brief (P13, P15, P17, P18): no floor to walk on, as the surveyor says.
- The short lines between the pillars of the southeast chamber: arches or low sills.

## Unsure
- West of the exit z4g8 the lines are paler, as the zone line fills the tunnel from wall to wall. That nobody gets past it comes from the data and is not tried in the game.
- The eight pillars are about 3 yalms wide, close to the size that can go (W-08). They stay because they shape the chamber.
- The high tunnels lie some 10 yalms over the hall but have the same floor tone. A narrower scale was tried with mg tone, which holds to its minimum of 120 yalms. Only the ledge and the arrow tell which side is high.
""")
