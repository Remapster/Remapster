import json
def e(i,f,t,box=None,meant=False,**k):
    d={"id":i,"for":f,"text":t}
    if box:d["applies_to"]={"box":box}
    elif k:d["applies_to"]=k
    if meant:d["meant"]=True
    return d
D,R=["decorator"],["decorator","reviewer"]
H=[
e("ring-gallery",R,"The ring gallery at 4 yalms round the furnace, its raised blocks at 6 and the wall walk at 13 to 14 round it. No way up from the hall is drawn because none was found: people walk under it, through three arches, to the corridor at -2. Its lines have full strength, as on the game map.",[636,935,765,1113],True),
e("furnace",R,"wall-t5a8da is only the foot of the furnace. The floor runs on under it. The inner rings and the small square the game map draws in it are a landmark for the decorator; the traced line wall-t8cf05 in walls.svg gives the next ring.",[656,979,754,1069],True),
e("arches",R,"The gallery's front is open at its three arches, near (755,992), (762,1024) and (755,1056). The arches are in the wall below the gallery's edge: they lead under it, not up to it.",[740,985,766,1063]),
e("doors-under-floor",R,"The terrace edge at 10 yalms and the hall wall under it are one line. It is open at the doors _6l3 and _6l2, 12 yalms below the terrace, so that the way into the two rooms shows. The block's edge over door _6l0 is open for the same reason.",[665,944,836,1104]),
e("rooms-under-walks",R,"The outlines of rooms 293, 294, 301 and 302 in interiors hold the part that shows and follow the upper floor's edge there. The rest of each room is dashed, in walls-hidden: compose does not dash a room under a floor that is no room. What reach calls islands here are these rooms.",[651,906,884,1134],True),
e("three-storeys",R,"Three storeys lie over each other: Cid's Lab at 10 (solid), the entrance hall at 0 (dashed under the lab and the walkways) and the sunken room 310 at -8 with its way down from the main hall (dashed).",[856,996,1012,1064]),
e("gunpowder-room",R,"One open room; reach splits it at its narrow neck in the north.",[923,906,987,974],True),
e("past-the-exit",R,"The exit z6l0 is at (1004,1024). Past it the game map draws the corridor to both its ends, so it is drawn whole on floor-L0 with its walls, not on context: there compose faded it into blots. It is open at its north and south ends, where the data ends. Its two arms run on under the walkways at 14 yalms, so reach takes them for islands.",[1003,921,1038,1127],True),
e("gold-buildings",R,"No outlines, by R-06: the three consulates and the Presidential Aide's Office, circles of about 43 px radius round (1101,921), (1203,921), (1101,1127) and (1203,1127); the President's Office, about 87 px round (1344,1024); the two Cannonries, about 29 px with their walls (F001), round (1452,909) and (1452,1139). The floor and the walls beside the consulates and the President's Office stop about 39 and 83 px from the centres, so the gold covers them (F004); smaller circles would uncover them. The walls beside the Cannonries are where they were, for the gold to cover their bends. The plain floor past the outer wall belongs under the gold, and the doors there have no line on purpose.",[1058,878,1480,1170]),
e("cannon",D,"The great cannon and its brick casing are left out: a landmark, about (1037,1007) to (1132,1041). The floor runs on under it.",[1036,1005,1134,1043]),
e("hull",R,"The game map draws one long rounded line round the west half, about y 893 and y 1152, round to x 620. The data has no floor or wall there that it follows, so it is not in the drawing. It is an outline of the whole building, for the decorator.",[618,890,1012,1155]),
e("lifts",D,"The two lifts, at (845,985) and (845,1063), run from the hall at -2 to the walkways at 10. They are open to the west below and to the east above.",[834,974,884,1074]),
e("stairs",D,"Stairs seen, all left as plain floor: (883-898, 973-986) and its mirror (883-898, 1062-1075), under the walkways; (972-998, 973-998) and (972-998, 1050-1075), up to the deck; before the consulates (1089-1113, 950-967), (1191-1215, 950-967) and their mirrors at y 1081-1098; before the President's Office (1240-1272, 1006-1042); (1320-1342, 909-937) and (1320-1342, 1111-1139), up to the deck at 17; the ramps at the Cannonries.",[883,909,1440,1139]),
e("platform-doorways",R,"The platform before Cid's Lab is entered by two doorways without doors, at (896,998) and (896,1050). The dashed wall of the side rooms below has a gap there on purpose, so that they read as open (F002).",[888,988,904,1060]),
e("banner-walls",R,"The two short lines at x 1054 are free-standing banner walls, drawn because the game map draws them.",[1050,970,1060,1078]),
e("pipes",D,"The circles at (806,934) and (806,1114) are big pipes with no floor inside. Smaller pipes come through the terraces near (858,934) and (845,1114); they are left out, as on the game map.",[790,918,870,1130]),
]
json.dump(H,open('out/handoff.json','w'),indent=1,ensure_ascii=False)

A=[
{"id":"F002","reply":"fixed","text":"In 3D both are open doorways. The line ends are moved back, so that about 8.5 px show open between them. The lower wall is left out between y 990 and 1005, and between y 1043 and 1058, so no dash lies in or beside either opening.","changed":["wall-te8c28","wall-t6506a","wall-t24464","wall-tfa76e","wall-t833e9"]},
{"id":"F003","reply":"fixed","text":"The lab's west wall runs on from (910,1014) to the wall at y 998, and from (910,1040) to the wall at y 1050.","changed":["wall-t7e6fa","wall-t238ee"]},
{"id":"F004","reply":"fixed","text":"The corners of the four floors and the wall points beside the circles are now about 39 px from the centres; the short walls beside the steps stay. The walls beside the President's Office are about 83 px from its centre, inside the 87 px circle. The gold is not in this sandbox, so this is checked by measure and over the game map, not under the gold itself.","changed":["floor-15","floor-16","floor-17","floor-18","wall-t01064","wall-t69ed0","wall-t46f47","wall-ta2d8c","wall-t07939","wall-tc43eb","wall-td65b0","wall-t3765a","wall-11","wall-12"]},
]
json.dump(A,open('out/replies.json','w'),indent=1)
open('out/report.md','w').write("""# Metalworks (237/0), cartographer, round r1

## What was done with each finding

- **F002, fixed.** The two doorways onto the platform before Cid's Lab are clearly open, and the dashed wall below no longer runs through them.
- **F003, fixed.** The lab's west wall now reaches the walls north and south of it.
- **F004, fixed.** The floors and walls under the consulates' circles and beside the President's Office are drawn in, so that the gold covers them. The short walls beside the steps stay.

Nothing else in the drawing was moved.

## Left out or moved on purpose

- The seven buildings the game map fills with gold have no outline (R-06).
- The great cannon, the furnace's inner rings and the long line round the west half are the decorator's.
- Small pipes through the terraces, pilasters and buttresses are left out.
- Walls a few px apart, such as the two faces of one wall, are one line.
- The hall wall is open at doors and arches that lie under an upper floor's edge, so that the ways in show.
- The corridor past the exit is on `floor-L0`, not on `context`, because compose faded it into blots.

## Unsure

- F004 could not be checked under the gold itself, which this role does not see.
- Whether players can get onto the ring gallery. No way up was found. If there is none, its lines should be at half strength (F-03).
- Whether the corridor past the exit should fade out.

## Checks

`svgq.py finish` finds nothing cut off but the places the handoff says are meant. It still lists loose ends (the banner walls, the open ends of the corridor past the exit, the walls beside the President's Office), doors without a line (the gold buildings, and the lifts' _6lj and _6lk) and drops (the tallest are mostly on the gold buildings, furniture and pipes).
""")
