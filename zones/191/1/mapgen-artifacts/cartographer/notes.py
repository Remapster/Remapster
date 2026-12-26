import json
D,R='decorator','reviewer'
h=[
("covered-stairways",[D,R],"The three built stairways lie under rock and are drawn as covered ways (E-08): paper floor, dashed sides. The canyon ways that lead to them, and the way to North Gustaberg, are open to the sky in the 3D view, so they are plain floor with solid walls, although the game map leaves some of them out.",{"box":[560,570,820,1520]}),
("stairs",[D],"Flights in the texture, all inside covered ways: about (794-806, 596-621), (666-678, 786-811), (597-621, 1370-1383), (723-747, 1497-1510). The drawing has plain floor there.",{"box":[560,570,820,1520]}),
("north-gustaberg-way",[D,R],"The game map does not draw this way. It is walkable from the exit and is drawn on purpose. It ends in a drop of about 3 yalm into the chamber at J-3 (ledge-1).",{"box":[1296,270,1460,420]}),
("ledges-at-mouths",[D,R],"Five canyon ways end in a drop of about 3 yalm, from wall to wall, down into a chamber: ledge-1 (1306,426), ledge-2 (1062,1130), ledge-3 (1194,1062), ledge-4 (618,1306), ledge-5 (810,1510). People can drop down there but not walk back up, so each may get a one-way arrow (E-09) from the canyon way down into the chamber: ledge-1 south-west, ledge-2 south-east, ledge-3 south-east, ledge-4 north-east, ledge-5 east. The brief has geyser markers just below ledge-1, ledge-2 and ledge-3; below ledge-4 and ledge-5 it has none. Whether a geyser carries people up is not in the data I have.",{"box":[600,410,1320,1526]}),
("pool-holes",[D,R],"Ten holes in the floor are the hot pools, for the decorator to fill with water. Four large: about (1056,416), (672,928), (736,1248), (1056,1504). Six small: about (922,597), (1242,853), (666,1237), (922,1237), (1114,1493), (1306,1621). Their outlines were read from the texture by eye. The game map draws no pools.",{"box":[600,340,1380,1700]}),
("puddles",[D],"The many small puddles in the brief's water list (about 24 square yalms and less) have no hole: they are shallow, and water placed under the floor there would not show.",{"box":[600,340,1380,1700]}),
("boulders",[D,R],"The traced loops inside the chambers are boulders and the rocks beside the pools. No line is drawn for them on purpose, and most of the drops svgq.py finish lists are theirs; the others looked at are the sloping rims of the chambers. The large rocks at the north-west side of the pools can be landmarks.",{"box":[600,340,1380,1700]}),
("side-spurs",[R],"Three short pointed spurs of the canyon wall, at (1110,970), (982,1076) and (1290,1322), are steep floor the data counts as walkable. The game map shows at most a faint bulge there. Kept on purpose.",{"box":[970,960,1310,1335]}),
("passage-shared",[D,R],"The three ways to 191/14 end open at (640,1376), (704,1504) and (768,1440). The game map closes the wall at the third one; the data goes on there into a built corridor.",{"box":[632,1360,800,1520]})]
M=[
('meant-north-exit',{'feature':'z5b2'}),
('meant-ledges',{'box':[598,336,1323,1377]})]
MT="svgq.py reach calls what lies behind the five ledges shut. That is meant (F001): the ledges are real drops of about 3 yalm that go one way, down, and all other chamber mouths are ramps and stay open. The tool needs a box this large, so it would also hide a new island inside it: read what it lists as meant."
json.dump([dict(id=i,text=t,applies_to=a,**{'for':f}) for i,f,t,a in h]+[dict(id=i,text=MT,applies_to=a,meant=True,**{'for':[D,R]}) for i,a in M],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Dangruf Wadi, 191/1: cartographer, r1

## This round
- F001: fixed. The five sheer drops at chamber mouths have a ledge now (ledge-1 to ledge-5). The heights and the 3D views agree with the finding: a rock step of about 3 yalm runs from wall to wall at each. In r0 I missed them: I looked only at the longest and tallest single entries of the drops list.
- The walls the ledges meet got one point more at most, and moved by 0.5 px or less. Nothing else changed.
- `svgq.py reach` now names the north exit and the northern part as shut. That is meant and marked so in the handoff. The mark needs a large box, so a new island inside it would be listed as meant too.

## What was drawn
- One level of natural canyon floor, with the 25 main traced wall lines round it. The lines were simplified, the gaps in the trace closed and stray ends cut.
- Three built stairways under rock as covered ways: the long one in the north-west that the game map shows faintly, and the two that lead to 191/14.
- Short ways past the two exits and the three passages.
- Ten holes in the floor for the four large and six small hot pools.

## Left out or added on purpose
- Boulders inside the chambers and the rocks beside the pools have no line, as on the game map.
- The five stray pieces of ground the surveyor named are left out.
- The way to North Gustaberg and the canyon and stairways in the west are walkable but missing on the game map. They are drawn.

## Checks
- `svgq.py finish`: lint and doors are OK. Reach names only what the five one-way ledges shut off.
- It lists about 1270 drops with no line beside walked floor. I did not look at each one. The tallest 15 and those longer than 14 px are boulders, or the sloping rims of the chambers, which the data counts as walkable.
- The drawn floor was compared with the walkable floor. The only large differences are the pools, the rocks beside them, and the covered ways, which are separate pieces.

## Unsure
- Whether people get back up at the geysers below ledge-1, ledge-2 and ledge-3. The brief has only their markers.
- Whether the way to North Gustaberg and the western loop should be covered ways, since the game map does not show them. They are open to the sky, so they are drawn openly.
- The three pointed spurs at (1110,970), (982,1076) and (1290,1322): walkable in the data but steep, and hardly on the game map. They could be cut straight.
- The pool outlines come from the texture by eye, to about 1 or 2 px.
- The small puddles have no hole.
""")

json.dump([{"id":"F001","reply":"fixed","text":"Checked in the height map and in mg view: a rock step of about 3 yalm runs across each of the five mouths. Drew ledge-1 to ledge-5 (rm-s-wall) along the edges you gave, each end on the wall it meets; the ends moved up to 2.2 px to land there. The floor stays on both sides and the other mouths stay open. svgq.py reach now calls the ways behind them shut; the handoff says that is meant.","changed":["ledge-1","ledge-2","ledge-3","ledge-4","ledge-5","floor-1","wall-t1d66f","wall-tcca0a","wall-t58bb4","wall-tebcf9","wall-tfec75","wall-tb5d3d"]}],open('out/replies.json','w'),indent=1)
