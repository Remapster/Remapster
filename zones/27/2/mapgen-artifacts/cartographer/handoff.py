import json
p='out/handoff.json';h=json.load(open(p))
new={"id":"hollows-are-ponds","for":["decorator","reviewer"],"text":"As the remark hollows-with-water asks, ten hollows are ponds and no pits: wall-9 (448,832), wall-20 (710,832), wall-21 (826,832), wall-29 (448,1216), wall-40 (710,1216), wall-41 (826,1216), wall-54 (1216,851), wall-55 (1216,941), wall-60 (1472,576) and wall-86 (1142,636). Their closed lines have no data-pit any more, so compose fills nothing, and no floor lies inside. For the decorator: fill each with the pond colour, rm-f-pond (S-03), right up to its line. The line is in the drawing already, so the pond needs no second edge. The floor data has deep water at the bottom, 6 yalm down and 2 yalm in the room at I-5; the 3D view does not show it. This takes back the older entries pits and upper-room-channel, which called them dry pits. The strip between the two ponds of a hall is a walked bridge and stays floor."}
out=[]
for e in h:
    if e["id"]=="pits": out.append(new);continue
    if e["id"]=="upper-room-channel":
        e["text"]="The narrow shape in the room at I-5, wall-86, holds water 2 yalm under the floor: a pond, see hollows-are-ponds. People walk round its south and east ends. The 6 px strip of floor north of its west end was left out so that one line serves for wall and pond edge. The game map does not show this room."
    if e["id"]=="sewer-channel":
        e["for"]=["decorator","reviewer","editor"]
        e["text"]="The sewer tunnels, the crossing at G-8 and four sewer rooms have a channel about 1 yalm below the walkways. Each side has a thin line, ledge-1 onward, as on 27/1, and the floor runs on over the bed, as F002 settled. The lines are open where steps lead in: (1152,1094), (1408,445), (1350,768), (1606,1024), the east side of the room at (1664,640), and the arch to the hall at (879,1169). Question for the editor: the brief's table Hollows with water lists these beds too, with deep water about 1.1 yalm down, and the 3D view does not show such water, so that it looks dry there says nothing. The remark hollows-with-water names only the ten deep hollows, and the game map shows plain ground here, so the channels are left as they were, with no water fill. Should they be water too? Then the floor over the beds has to come out, and 27/1 should be drawn alike."
    out.append(e)
json.dump(out,open(p,'w'),indent=2,ensure_ascii=False);open(p,'a').write('\n')
open('out/report.md','w').write('''# Report, map 27/2, round r0

A run for a regeneration ticket. The drawing of the last run was kept; only the marks named below changed.

## Remarks

- hollows-with-water: done. The pit mark is off the ten closed lines wall-9, wall-20, wall-21, wall-29, wall-40, wall-41, wall-54, wall-55, wall-60 and wall-86. The lines are the same in place and size, with no floor inside, and the preview has no brown fill left. The handoff asks the decorator for the pond colour and takes back what it said about dry pits.
- ledges-at-ladder-openings: done in the last run and kept, ledge-28 to ledge-33.

## Checks

- Doors: all three open.
- Reach: five islands, all shut only by the ledges at the ladder openings. Ladders lead over them, which the check does not know.
- Lint: 29 loose ends and 6 stubs, as before: the thin walls beside the arches, one channel line and the door jambs.
- Drops: six of 1.3 yalm without a line, each 2.5 yalm long, at the sides of the steps in the three small rooms. Left out as small.

## Left out on purpose

- The ways behind the bars at the ends of the sewer tunnels.

## Unsure

- The sewer channels: the brief lists deep water in their beds too, about 1.1 yalm down. The remark names only the ten deep hollows, F002 settled the channels as whole floor with lines, and the game map shows plain ground, so they stay as they are. The handoff asks the editor whether they should be water, here and on 27/1.
- Until the decorator fills them, the ten hollows show bare paper.
- The two ways to map 27/3 at E-8 and M-8 are ladders up a solid wall. A fading piece of floor follows the rule for passages, but may suggest a corridor.
- The stub at C-8 has a ladder too, but the brief lists no passage there, so it stays closed.
''')
