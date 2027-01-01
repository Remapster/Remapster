import json
L=json.load(open('out/labels.json'))
for l in L['labels']:
    if l['id']=='elevator':
        l['note']='brief: the handoff "lift" asks for the label Elevator; the game map prints none. Type door (E-10, ticket-2026-12-31). Above the plank bridge, as no nearer place for the smaller word is clear of walls and of the grid line y=832'
json.dump(L,open('out/labels.json','w'),indent=2,ensure_ascii=False)
H=json.load(open('out/handoff.json'))
for h in H:
    if h['id']=='elevator-leader':
        h['text']="Elevator has the type door now (E-10, F002, ticket-2026-12-31). Its place and leader are unchanged, and the leader still crosses four lines: the plank bridge north of it (two), the yard's edge and the lift's own side. A nearer place was looked for with the smaller word, 88 by 27 px: between bridge and lift the grid line y=832 runs through it, and on the land south of the lift and on the terrace east of it, it crosses a wall. North of the plank bridge it could come about 13 px closer, but would then sit tight between two walls and the leader would cross the same four lines."
json.dump(H,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F002","reply":"fixed","text":"Elevator has the type door: small, slanted and pale (E-10). Place and leader are as they were. I looked for a nearer place, as the ticket asks: within 160 px of the lift every clear box lies north of the plank bridge, at best about 13 px closer, tight between two walls and with the same four lines crossed. So the word stays.","changed":["elevator"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Decorator's report, 141/0 Fort Ghelsba, r0

One finding and one new remark, both about the word Elevator. This run changed only that label; the rest is as it was.

## Finding and remarks
- F002 and ticket-2026-12-31: Elevator now has the type door, small, slanted and pale (E-10). I looked for a nearer place for the smaller word and found none that is better, so place and leader are unchanged:
  - Between the plank bridge and the lift, the grid line y 832 runs through the word.
  - South of the lift and on the terrace east of it, the word crosses a wall.
  - North of the plank bridge it could come about 13 px closer, but tight between two walls, and the leader would cross the same four lines.
- south-exit-arrow-off-terrace: done in the run before, unchanged. The arrow starts at 961,1207 and ends at y 1255, not at about 1275, as the name and its line Map #1 need the room above the grid line y 1344.

## Drawn, unchanged
- 13 watchtowers as small six-sided landmarks and six war machines as plain blocks. Both block the floor; the game map has neither.
- No water, woods or stairs: the game map shows none, the river is far below, and the climbs are ramps.

## Labels
- The game map prints no name but the title. The only added name is Elevator, which the brief asks for.
- Ghelsba Outpost (z3x0) in the west; one Yughott Grotto with two arrows for z3x4 and z3x2 in the east; one Yughott Grotto for z3x6 in the south.

## Unsure
- The leader of Elevator still crosses four lines, more than N-11 allows.
- Whether the watchtowers and war machines help enough, as the game map leaves them out. They can go without touching anything else.
- One watchtower, at 992,1208, is left out because it stands over the dashed tunnel. The 19 small raised huts are left out as well.
- The second arrow in the east hangs on a label without text, the only way I found to give one name two arrows.
- The arrow of z3x6 points south, though the tunnel goes on east under the terrace. Its shaft lies almost on the grid line x 960, as the remark asks for x 961.
""")
