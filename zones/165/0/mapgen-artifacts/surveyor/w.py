import json
A=["cartographer","reviewer"]
h=[
("one-trim",A,"One trim, `hall`, shows the whole map: there is one storey, and only ceilings and the tops of tall things are cut, 3 yalms over the floor. There is no game map, so no shape it draws is lost.",[110,220,400,292]),
("rim",A,"The rim of the walks and the round arena is a low stone wall, about 2.5 yalms high inside, that nobody gets over. Draw the wall there. The dark rock outside it lies near floor height in the pictures, but it is only the bare outer lip of the slab, open to the sky, sloping down and out of reach. I take it for no floor: leave it bare paper.",[134,220,376,292]),
("spikes",A,"The small white holes along the rim are thin stone spikes on that wall, cut off at 3 yalms and hollow. They belong to the same mesh as the floor, so they cannot be kept alone. They are no holes in the floor.",[168,232,340,280]),
("galleries",A,"Each end hall has a curved row of pillars with low sills between them. Behind it, north and south, lies a narrow strip of laid floor at 6.0 yalms, up to the outer wall. The data has no way onto it: the sills and a row of small spikes at the walk's end close it. It is a part nobody can reach (F-03): paler lines. The four strips, west and east, mirror each other.",[138,234,370,278]),
("hall-step",A,"The end halls join the walks only through a short gap in the middle of the pillars, about x 156 and x 352, y 256. The step there is about 0.3 yalm and can be walked.",[154,250,354,262]),
("stairs",["cartographer","decorator","reviewer"],"Two flights on each walk lead from the arena at 0 up to the end halls at 6.0 yalms: x 167 to 170 and 183 to 190 in the west, x 318 to 326 and 338 to 341 in the east, y 252 to 260.",[166,251,342,261]),
("braziers",["cartographer","decorator","reviewer"],"The orange dots in the end halls are braziers about 3 yalms high, on floor: at (141, 250), (141, 262), (160, 251), (160, 261) in the west and (367, 250), (367, 262) in the east. They hide the only floor the trim does not show, under 3 square map units in all.",[138,248,370,264]),
("west-way",A,"Behind the west door (_4l1) a straight covered corridor runs west from x 138 and ends at a blank wall near x 110. The data calls it reached floor, to about x 118. No exit of the data stands there. I take it for the way to the other map of the zone, the Arena (165/101), but did not see proof. The red barrier along y 254 is the corridor's north wall and the door's frame.",[108,250,142,262]),
("east-way",A,"Behind the east door (_4l0) the corridor to Castle Zvahl Keep starts at x 370. The cross lines at its far end in the wall lines are only where the 3D shape stops; the way fades out there.",[368,250,400,262]),
("towers",A,"The four round shapes north and south, the four small ones beside the walks and the long bands of rock at the corners are far towers and cliffs cut through at the trim's height. Their tops in the pictures lie far below the floor. Nobody walks there and no way leads there. They are left in the pictures, as they hide no floor.",[95,140,415,370]),
]
json.dump([dict(id=i,**{"for":f},text=t,applies_to={"box":b}) for i,f,t,b in h],open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Surveyor's report, 165/0 (Throne Room), round r0

## Trims

- `hall`: the whole map, which has one storey: two end halls, two walks with stairs, the round arena. One operation: a cut 3 yalms over the floor, for the ceilings and the tops of tall things. The cover passes: 99.9 % of the floor shows, and there is no floor that no picture shows.

No `notfloor` or `scenery` was needed, and the wall line settings are the defaults. The preview has 11 lines, with no crossings and no loose ends. It also has stray lines on the rock beside the end halls, for the cartographer to cut.

## Remarks and findings

None in this round. There is no game map to compare with.

## Unsure

- The west corridor behind the door at (138, 256): the data calls it reached, but has no exit there. I take it for the way to the Arena (165/101).
- The strips behind the pillars of the end halls: the data gives no way onto them. I hand them on as a part nobody can reach (F-03).
- The rock lip outside the rim is near floor height in the data. I take it for no floor; the reviewer may see it otherwise.
""")
