import json
h=json.load(open('out/handoff.json')); by={e['id']:e for e in h}
D=["decorator","reviewer"]
by['dark-hollows'].update(text="Four dead ends stop at a hollow with water each: (605, 1003), (995, 1238), (1579, 1123) and (1130, 739), wall-66, wall-67, wall-68 and wall-69. They are ponds, not pits (remark hollows-with-water, W-12). What this handoff said before, that they are dry pits which compose fills brown, is taken back. Decorator: fill each with rm-f-pond (S-03), inside its closed line. The lines carry no mark any more, stay where they were as the edge, and there is no floor inside. The game map has gold spots at the first three; it does not draw the fourth, nor its dead end.")
i=h.index(by['way-to-85-0'])
h[i:i+1]=[
{"applies_to":{"box":[476,1048,780,1320]},"for":D,"id":"west-cave","text":"The west cave belongs to this map now (#950) and is drawn, in the group west-cave: the yard, the way north to the river, the way east to the gate at (776, 1120) and the dead end south. The old entry way-to-85-0 is taken back: at (543, 1088) and (768, 1120) the ways go on inside this map and lead to no other one. Anything there that points to map 85/0, such as a name, an arrow or a link, has to go. The band of rock along the foot of the yard's wall, about 2 yalms high and under 10 px wide, has no line of its own (W-05)."},
{"applies_to":{"box":[532,1080,558,1096]},"for":D,"id":"north-way-door","text":"The two short built ends at (540, 1088) and (547, 1088), wall-73 and wall-74, are the stone wall with the door _2d2; the gap is the door. The way is open on both sides of it and ends at the river's bank, at the thin line wall-46."},
{"applies_to":{"box":[500,1132,528,1164]},"for":D,"id":"west-cave-house","text":"The built rectangle at (510, 1148), wall-t3b4d9, is probably Maison de Beaulaurand: the leader of that name on the game map ends beside it. Nobody gets in, so it is closed. Its porch and steps on the east side are plain floor here."},
{"applies_to":{"box":[600,1296,612,1308]},"for":D,"id":"west-cave-well","text":"At the end of the south dead end, at (606, 1302), stands a well with a roof on four posts. It has no line; the floor runs on under it. The game map does not draw it."}]
by['huts'].update(text="The thirteen small built rectangles in the yards are huts nobody enters: solid, no door on purpose. The game map leaves them out. The open sheds are not drawn. The thirteenth is the house in the west cave (west-cave-house).",applies_to={"box":[500,745,1490,1290]})
t=by['river-banks']; assert 'the dead end with the pit' in t['text']; t['text']=t['text'].replace('the dead end with the pit','the dead end with the pond')
json.dump(h,open('out/handoff.json','w'),indent=2)
json.dump([{"id":"F010","reply":"fixed","text":"Each of the four lines ends 2 px earlier, on the water side: wall-54 at (1043, 911), wall-48 at (687, 1042), wall-49 at (751, 1042), wall-50 at (911, 1069). Seen at zoom 14 in the preview, each ends inside the shore wall and nothing shows on the land side.","changed":["wall-54","wall-48","wall-49","wall-50"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
k=r.index('## Added, the traced lines'); old=r[k:]
old=old.replace("- Whether the ditch round","- Whether the ditch round")
open('out/report.md','w').write("""# La Vaule [S], map 85/1, round r0

## This round
- The west cave (#950) is drawn: the yard with its house, the way north through the door _2d2 to the river, the way east through the gate _2d1, and the dead end south. The two short pieces that stood for ways to map 85/0 are gone; the floor now runs through both openings without a seam.
- hollows-with-water, done: wall-66 to wall-69 have no pit mark any more. Their lines are where they were, with no floor inside, and the handoff asks the decorator for the pond colour. The older note about dry pits is taken back. The abbey's three pits, wall-70 to wall-72, are unchanged.
- F010, fixed: four thin bank lines end 2 px earlier and no longer poke out past the shore wall.
- The two wall ends at the door _2d2 start 1 px further in, so that they do not poke out behind the rock wall.
- Walls and floors not named here are unchanged.

## What is drawn
- The ground of the fort as natural floor, with natural walls along the traced lines.
- The river as an open channel, one line along each shore. Low banks people can stand on are floor with a water edge.
- Six bridges over the river, with the shore dashed under them, and the bent bridge up to the abbey's mound.
- Thirteen huts and the two gates with built walls.
- Four ponds at dead ends, the large pond, and three pits in the ditch round the abbey.
- The road to Jugner Forest [S], a little past the edge.

"""+old.rstrip()+"""
- Whether the house in the west cave is Maison de Beaulaurand. The name's leader on the game map ends beside it; no data says so.
- The south dead end of the west cave ends at y 1314, as in the data; the game map draws it about 10 px longer.
- The wall lines were traced again since the last run. In the older parts of the map I kept the approved lines; near (736, 1190) and (730, 1240), for example, they lie up to about 7 px from the new trace.
""")
