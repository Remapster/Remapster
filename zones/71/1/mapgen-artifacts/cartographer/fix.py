p='scratch/draw.py'; s=open(p).read()
import re
for i in('wall-t8312d','wall-tddf04'): s=re.sub(r"\n W\('%s'[^\n]*"%i,'',s)
s=s.replace("M1024,947 L947,947 L947,1013'","M934,1013 L947,1013 L947,947 L1101,947 L1101,1013 L1114,1013'")
s=s.replace("M947,1035 L947,1101 L1024,1101'","M934,1035 L947,1035 L947,1101 L1101,1101 L1101,1035 L1114,1035'")
s=s.replace("M947,1013 L856,1013 L856,1035 L947,1035'","M934,1013 L856,1013 L856,1035 L934,1035'").replace("M1101,1013 L1192,1013 L1192,1035 L1101,1035'","M1114,1013 L1192,1013 L1192,1035 L1114,1035'")
open(p,'w').write(s)
import json
A=["decorator","reviewer"]
h=[
("no-exit",[848,924,1200,1124],"Both corridors end at a wall on purpose. In the models a shut double door stands at each end, the data has no zone line there and the brief lists no exit; T-06 then asks for no opening. The game map closes the west end too, but writes 'Aht Urhgan Whitegate' with an arrow beside it, and leaves the east end open without a label. Whether the west label is wanted is for the decorator and the reviewer to settle.",1),
("rim",[926,926,1122,1122],"The rim is the ring between the two squares, the top of a wall about 6 yalm up that nobody walks on. It keeps the colour of the land, where the game map has it as light as the floor. The two corridors run through it to the arena, so the outer square is open where they pass.",0),
("gates",[930,1009,1118,1039],"The four short strokes at x 934 and x 1114 are the jambs of the two gates. The opening between them has the true width of the doorway, about 4.5 yalm. lint lists them as stubs; they are meant.",0),
("fire-stands",[984,984,1064,1064],"The four dots of the game map are the feet of tall fire stands, about 6 px wide, at (992, 992), (1056, 992), (992, 1056) and (1056, 1056). They are not in the floorplan: the decorator draws them.",0)]
for n,x,y in[("nw",965,945),("n",1010,945),("ne",1055,945),("sw",965,1091),("s",1010,1091),("se",1055,1091)]:
    h.append(("stand-"+n,[x-2,y,x+30,y+12],"A stand, one of the six boxes of the game map: a counter under a stone arch. Nobody walks inside, so the box is closed, with plain floor in it. It takes the width of the arch and the front of the counter, so it is shallower than on the game map, whose box covers the awning that people walk under.",1))
json.dump([dict(id=i,**{"for":A},text=t,applies_to={"box":b},**({"meant":True} if m else {})) for i,b,t,m in h],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# The Colosseum, 71/1: cartographer, r0

No remarks and no findings this round.

## Drawn
- The arena as one straight square, and the two corridors, as built walls on laid floor.
- The outer edge of the rim, drawn from the pictures at 928 to 1120 px: the traced lines have only two short strokes of it.
- The six stands as closed boxes on the north and south walls, as on the game map.
- The two gates, open at the true width of the doorway.

## Moved or left out on purpose
- The broken traced lines at the stands became plain boxes: the width is that of the stone arch, the front that of the counter. They are 8 px deep, about half as deep as on the game map, because people walk under the awnings.
- The inner square runs on behind the stands, and is drawn as one line for the north half and one for the south.
- The corridor ends moved 1 px at the west, so that both sides are alike.
- The game map's outer square crosses the corridors; here it is open there, since people walk through.
- The four fire stands are left for the decorator.

## Unsure
- **The west end.** The game map names Aht Urhgan Whitegate there with an arrow, but the data has no zone line and the models have a shut door. It is drawn closed, and so is the east end, which the game map leaves open.
- **The rim's colour.** It has the colour of the land, as the top of a wall. The game map shows it as light as the floor.
- **The depth of the stands**, if the game map's deeper boxes are preferred.
''')
