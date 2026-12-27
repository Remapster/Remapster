p='scratch/build.py'; s=open(p).read()
a="    a.gaps+=[t([(-6,-32),(7,-32)]),t([(-6,32),(7,32)])]"
assert a in s
s=s.replace(a,"    a.gaps.append(t([(-6,-32),(7,-32)]))\n    if not hall_side: a.gaps.append(t([(-6,32),(7,32)]))").replace("def gallery(a,t):","def gallery(a,t,hall_side=False):")
b="for t in (at('n',832,1088),at('n',832,1152),at('l',960,1280)): gallery(m,t)"
assert b in s
s=s.replace(b,"gallery(m,at('n',832,1088)); gallery(m,at('n',832,1152)); gallery(m,at('l',960,1280),True)")
open(p,'w').write(s)
import json
T=[('north-tower',[873,482,1175,671]),('west-tower',[417,809,607,1111]),('east-tower',[1441,809,1631,1111]),('southwest-tower',[617,1441,919,1631]),('southeast-tower',[1129,1441,1431,1631])]
h=[{"id":i,"meant":True,"text":"An island on purpose: this tower joins the main building by teleport only, no floor leads there. The game map draws it the same way, as halls and corridors, so it is floor with walls and no room.","applies_to":{"box":b}} for i,b in T]
def e(i,f,t,b): h.append({"id":i,"for":f,"text":t,"applies_to":{"box":b}})
e("open-shafts",["decorator","reviewer"],"The brown shapes in the two long halls and in the six ring rooms (one in each tower, one in the main building) are open shafts, marked as pits. The ground lies 16 yalms down and the views of maps 0, 1 and 3 show no floor there. The small walkable patch in the middle of the central shaft joins nothing, so it is left out.",[996,864,1052,1312])
e("central-structure",["decorator"],"A tall structure on three legs stands in the middle of the central shaft at (1024, 1088). It is not in the drawing; it may make a landmark.",[1006,1070,1042,1106])
e("middle-hall-columns",["decorator","reviewer"],"Four thick columns stand at the side walls of this hall, at about (1010, 1013), (1038, 1013), (1010, 1035) and (1038, 1035), on bases 1 yalm high. They are left out of the walls and the floor runs on under them.",[1003,992,1045,1056])
e("two-bridges",["decorator","reviewer"],"Two footbridges 6 yalms up cross the octagon rooms from west to east; the way below runs north to south. The short faint lines are the octagon's side walls under the bridge ends.",[940,1142,1108,1162])
e("split-halls",["decorator","reviewer"],"Three halls on two storeys, centres (896, 1152), (1024, 1152) and (1152, 1152). The lines inside are ledges: floor at 0 at the north and south doors, a landing at 3 in the middle, floor at 6 at the west and east doors. Two ramps join them, one along each side of the landing, and stay open at their ends.",[868,1121,1180,1183])
e("gallery-platforms",["decorator","reviewer"],"The line round the platform in each of the six outer rooms is a drop of 6 yalms from the gallery to the room. It follows the true rim, which hangs over the wall below it. People can drop here and not climb back.",[800,1056,1248,1312])
e("shared-walls",["reviewer"],"The small gallery rooms next to the six outer rooms share one line with their neighbours, where the data has two walls 2 to 3 px apart. Two lines would run together at this scale.",[800,1056,1248,1312])
e("ramps",["decorator"],"Ramps lie in the corner rooms, the corner plazas, the ramp halls and the split halls, between the ledges that end free. The drawing has plain floor there.",[800,860,1248,1312])
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# The Garden of Ru'Hmet, map 35/2: cartographer, round r0

There was no feedback and there were no findings, so there is no `replies.json`.

## How it is drawn
- The map repeats a few kinds of room. I measured each kind once and set it at its places, turned or mirrored (`scratch/build.py`). The lines are my own and carry no traced ids.
- All floor is laid floor, all walls are built walls.
- The five towers are floor with walls and not rooms, as the surveyor advised and the game map shows.
- All 11 doors in the brief are open. The openings are 10 to 12 px, for doors of 9 px.

## Moved or left out on purpose
- The gallery side rooms share one line with their neighbours; the data has two walls 2 to 3 px apart. Some of these walls moved by up to 3 px.
- Side rooms are plain chamfered squares; their small niches are left out.
- Left out: false doors in walls, wall fittings, the four columns in the middle hall, small bulges in the shafts of the long halls.
- The inner square of the corner plazas has no line: it is about 1 yalm lower, by a slope.
- Traced lines inside the hexagons are not used; the surveyor calls them wrong.

## Checks
- `lint` lists the free ends of ledges beside ramps, which are meant, and eight 2 px pieces of wall at the bridge ends.
- `reach` counts the five towers as islands; they are marked as meant.
- `drops` still lists places with no line. I looked at the list and its positions, not at each place: the tallest are the columns of the middle hall and wall edges, and most of the rest lie in the hexagons.

## Unsure
- **Hexagons at the ends of the towers.** The middle is about 2.7 yalms up and the outer floor about 1.8 yalms down, and I could not see clearly how they join. I drew plain hexagons, as the game map does. There may be a ledge round the middle.
- **Shafts as pits.** The views of maps 0, 1 and 3 were empty there. The floor at the bottom of the long halls is paved, so if people do walk there on some map, these are holes and not pits.
""")
