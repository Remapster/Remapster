import json
p='out/trim.json';t=json.load(open(p))
h,r=t['trims'];r['name']='stairs'
h['why']="the round hall, its spiral stairs, the way in under them, and the room in the north"
r['why']="the spiral stairs where they run over the way in from the south gate"
r['ops'][0]['why']="underside and wall of the stairs' next turn, over this one"
w=["ceiling of the room, the stairs over the way in, the great root in the east",
"tops of the outer and inner wall; the stairs in this half stay under 16.5",
"tops of the walls beside the stairs, which are at 16 to 18.5 here",
"tops of the walls beside the stairs, which end at 21.1",
"wall tops, lintel and root over the stairs down to the basement, which are at 0.5 and lower"]
for o,x in zip(h['ops'],w):o['why']=x
json.dump(t,open(p,'w'),indent=1)
C=["cartographer","reviewer"];A=["cartographer","decorator","reviewer"]
def b(*a):return {"box":list(a)}
H=[
("two-trims",C,"The hall trim shows everything but the stairs over the way in from the south gate; the stairs trim shows those (height 15.25 to 17.25). One flight in the game: it runs unbroken over the way in. Below, the way in is at height 0. Use the stairs trim only in this box; elsewhere it still has the ceiling of the room and the root.",b(243,392,269,423)),
("cut-ends",A,"Two straight ends of the floor are where the data was cut, not walls: the stairs down to the Basement, about (358, 307), and the stairs up to the Second Floor, about (328, 380). Leave both open.",b(312,297,372,392)),
("root",A,"A great root comes up through the broken floor of the hall and leans out over the stairs down to the Basement, up to height 19. The hall trim cuts it at about height 3, so only its foot shows as a dark round patch. The floor and stairs under it are walked. Nobody walks on the root.",b(312,256,370,292)),
("vault",C,"The vault over the way in from the south gate is removed in the hall trim; it hid both sides of the floor. The way is covered by the vault and by the stairs over it.",b(243,384,269,438)),
("fireplaces",A,"West and east, each: a recess in the wall with a dark back, a mantel at height 5.5 and a low basin before it, which is the hollow with water of the brief. The wall lines of the mantel (box 165-179, 331-353 and 333-348, 329-352) lie behind the hall wall, the west one under the stairs. They are no rooms and no doors.",b(165,322,348,353)),
("turrets",A,"Three small solid turrets with domed tops and walled-up arches stand against the hall wall: about (171, 307), (195, 368) and (317, 368). The tops are no floor. The arches in the walls are walled up too: no doors.",b(166,298,325,376)),
("wall-tops",["reviewer"],"What the cover lists as shown nowhere is wall tops, ledges, lintels and the root, at heights far over the floor beside them; most have nothing drawn at all. The patch at (1272, 1474) px is the floor data inside a solid turret.",b(140,176,373,438)),
("floor-holes",["cartographer","decorator"],"The eight small dark diamonds round the basin are square holes in the paving, not pillars.",b(217,268,295,346)),
]
json.dump([{"id":i,"for":f,"text":x,"applies_to":a} for i,f,x,a in H],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Heavens Tower, 242/102: surveyor, r0

There is no game map and no feedback for this map.

## Trims

- `hall`: the round hall, the spiral stairs, the stairs down to the Basement, the room in the north and the way in from the south gate. A cut 3 yalms over the floor takes off the ceiling of the room, the stairs over the way in and the great root in the east. The vault over the way in is dropped, as it hid both sides of the floor.
- `stairs`: the stairs where they run over the way in, at height 15.25 to 17.25.

Marked as not floor: wall tops, ledges, lintels, the two mantels, the tops of three turrets, and the root. The boxes start above the stairs beside them, so no step is taken out.

## Cover

COVER

## Unsure

- The brief lists two doors as passages, m6q4 (Basement) and m6q5 (Second Floor), at (1374, 1438) and (1160, 1614) px. At those spots I found no door on this map's floor. I take the stairs as the ways between the maps.
- The brief calls the basins at the two fireplaces deep water. The pictures only show them dark.
- The holes in the paving round the central basin are drawn as holes in the pictures, but the floor data runs over some of them.
""")
