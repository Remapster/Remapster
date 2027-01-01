import json
p='out/drawing.svg'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r('L1184,819 L1293,819"','L1184,819 L1293,819 L1293,832"')
r('d="M1293,819 L1293,845','d="M1293,832 L1293,845')
r('d="M1139,1325 L1165,1325 L1165,1248','d="M1139,1300 L1139,1325 L1165,1325 L1165,1248')
r('L1139,1248 L1139,1325"','L1139,1248 L1139,1300"')
r('L1267,1363 L1293,1363"','L1267,1363 L1293,1363 L1293,1300"')
r('L1293,1203 L1293,1363"','L1293,1203 L1293,1300"')
open(p,'w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    i=e['id']
    if i=='blocks-need-rubble':
        e['id']='rubble-walls'
        e['text']="Heaps of rocks fill the way from side to side at four places, and each has a full wall line across it (E-01): (1280, 819), (1152, 1325), (1293, 704) and (1280, 1363). At the last two the line stands at the far side of the heap, because people get some way into it and a chest stands at its near edge. The line at (1293, 704) closes the low way under the crossing, not the upper way; it lies on the upper way's edge. The ways behind go on with paler lines (F-03)."
        e['applies_to']={'box':[1134,686,1300,1368]}
    elif i=='great-hall-stairs':
        e['text']="The east end of the great hall is a platform 1 yalm high. It has no line, as the game map draws none (W-05, F003). Short stairs lead up to it at (1537, 970) and (1537, 1078). Wide stairs go down from the west part of the hall, about x 1430 to 1490. The game map draws neither."
    elif i=='unreached-south':
        e['text']=e['text'].replace('nor the upper way south of the crossing','nor the upper way south of the rubble at (1280, 1363)')
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
E=[
("F001","fixed","The edges of the upper way now run past the low way as plain full lines to y 1363, and the paler lines start there. The low way's walls stay paler right up to them. The blob at (1139, 1325) is gone too: the full line turns the corner there into the new line across the way.",["wall-tdc1f6","wall-tb5a47","wall-t61a41","wall-413","wall-t1433e"]),
("F002","fixed","All four ways have a full wall line across, at the places you gave: y 819 from x 1267 to 1293 (part of wall-t61316), y 1325 from x 1139 to 1165 and y 1363 from x 1267 to 1293 (both part of wall-tdc1f6), and x 1293 from y 691 to 717 (new, wall-417, on walls). Floor and paler lines behind are kept. The fallen slab at (815, 832) has no line. So that the corners are clean, some lines now join on a straight stretch: at (1293, 832), (1139, 1300) and (1293, 1300).",["wall-t61316","wall-t27fa1","wall-tdc1f6","wall-tb5a47","wall-t1433e","wall-417"]),
("F003","fixed","The three lines are gone and the floor is plain. I read W-05 as holding for any platform up to about 1.5 yalms, not only a wooden one; its picture shows a stage of 1 yalm as plain floor. The height map gives 1.0 yalm here, and the game map draws nothing. The ledge in the store room stays.",["ledge-1","ledge-2","ledge-3"])]
json.dump([dict(id=a,reply=b,text=c,changed=d) for a,b,c,d in E],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Sacrarium, map 28/2: cartographer, round r0

A regeneration ticket asked for wall lines at the ways closed by rubble. There were no remarks and three findings. The rest of the drawing is as it was.

## What I changed
- F002: a full wall line stands across each of the four ways that rubble fills, at (1280, 819), (1152, 1325), (1293, 704) and (1280, 1363). The texture, the floor people reach and, at three of them, the 3D view show the heap from side to side; my 3D picture of the one at (1280, 819) was blocked by a wall. The floor and the paler lines behind are kept.
- At (1293, 704) and (1280, 1363) the line is at the far side of the heap, up to 18 px from the spot the ticket names. People get some way into the heap there, and a chest stands at its near edge.
- F001: the edges of the upper way at the south crossing run on to the new line, so the two dark stubs are gone.
- F003: the front of the platform in the great hall has no line any more. It is 1 yalm high and the game map draws nothing there.

## Left as it was on purpose
- The fallen slab at (815, 832) leaves the way open and has no line.
- The ledge in the store room is 2 yalms high and stays.
- The 12 small shapes beside the ways to the great hall are closed doors or recesses with no floor behind.

## What the checks still list
- `lint`: the narrow door frames beside corridor walls, and the open ends of the data.
- `reach`: only the parts nobody reaches, marked as meant.
- `doors`: `_0rw` and `_0su`, 1 px boxes in the wall beside the rock doors.
- `drops`: a short step beside the ledge in the store room, and the fallen slab.

## Unsure
- W-05 names a wooden stage first, and this platform is of stone. I took the rule to hold for it too.
- The line at (1293, 704) closes the low way but lies on the edge of the upper way. It can be read as a darker piece of that edge.
- Pit or plain floor: the squares at the junctions are only 2 yalms deep.
""")
