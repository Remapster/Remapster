import json
p='out/handoff.json';h=json.load(open(p));E={e['id']:e for e in h}
beds=json.load(open('scratch/beds.json'))
E['sewer-channel'].update({"for":["decorator","reviewer"],"text":
"The sewer channels are water, as the remark sewer-channels-are-water asks; it settles F004. The floor is out of the beds of floor-16, floor-20, floor-21 and floor-22, and out of the small corner of floor-5 where the bed runs on under the arch at (883,1163). The thin lines ledge-1 to ledge-27 are the edges and have not moved; the ledges beside the channel stay floor. For the decorator: fill the beds with the pond colour, rm-f-pond (S-03), as on the map 27/1, right up to the lines, and to the wall where a bed touches it: the crossing at G-8, the barred ends and the east side of the room at M-5. The lines are the edges already, so no second edge is needed. End the water where the steps go down to it, with no line there: y 1094 at (1152,1094), y 442 at (1408,442), x 1350 at (1350,768), x 1606 at (1606,1024), y 653 at (1690,653), and the slant from (873,1155) to (893,1175). The step lines you have there belong on the floor side of these ends. The three beds as closed shapes, in px: north "+beds[0]+" ; east "+beds[1]+" ; middle "+beds[2]+" . This takes back what older handoffs say about whole floor over a dry bed."})
for k in ('walkways-north','walkways-middle','walkways-east'):
    E[k]['text']="The strips between a channel line and the wall are the walkways of the sewer. The channel beside them is water, about 1.1 yalm down, so these strips are not cut off by mistake."
E['walkways-east']['text']+=" The room at M-8 with its way to map 27/3 and the room at M-5 are reached from the hall at I-6 only across the water."
E['reach-at-ladders']['text']="svgq reach reports six islands. Five are shut by the ledges at the ladder openings, ledge-28 to ledge-33, which reach does not know as climbs. The sixth is new: the halls in the south-west and those in the middle are now apart, because the channels between them are water. Steps lead down into it, so people probably wade through. They are not marked as meant, since a box that large would hide real mistakes."
new={"id":"arrivals-in-water","for":["decorator","reviewer"],"text":"The two places where people drop in from map 27/3, (1026,894) in H-7 and (1280,1150) in J-9, lie in the beds of their rooms, so they are in the water now and have no floor under them. That follows from the remark sewer-channels-are-water and is no mistake."}
h=[e for e in h if e['id']!=new['id']]; h.insert([e['id'] for e in h].index('sewer-channel')+1,new)
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False);open(p,'a').write('\n')
open('out/report.md','w').write('''# Report, map 27/2, round r0

A run for a regeneration ticket. The drawing of the last run was kept; only the floor of the sewer channels changed.

## Remarks

- sewer-channels-are-water: done. The floor is out of the beds of floor-16, floor-20, floor-21 and floor-22. The thin lines, ledge-1 to ledge-27, have not moved and are the edges; the ledges beside the channel stay floor. The floor ends where the steps go down to the water, at six places. One floor the remark does not name changed too: a small corner of floor-5, about 16 square yalms, where the bed runs on under the arch at G-9. The handoff asks the decorator for the pond colour and gives the shapes of the beds.
- hollows-with-water: done in the last run and kept.
- ledges-at-ladder-openings: done in an earlier run and kept, ledge-28 to ledge-33.

## Checks

- The cut was compared with the texture, the heights and the walked floor: the walked floor stops at the same lines. Only narrow strips of it cross the beds, at the ribs of the ceiling; they were left out.
- Doors: all three open.
- Reach: six islands, one more than before. Five are shut by the ledges at the ladder openings, where ladders lead over. The sixth comes from the water between the crossing at G-8 and the sewer east of it.
- Lint: 29 loose ends and 6 stubs, as before.
- Drops: six of 1.3 yalm without a line, each 2.5 yalm long, at the sides of the steps in the three small rooms. Left out as small, as before.

## Left out on purpose

- The ways behind the bars at the ends of the sewer tunnels.

## Unsure

- Whether people can wade through the channels was not tried in the game. Steps lead down into them, and the way to map 27/3 at M-8 is reached from the hall at I-6 only across the water. If people do cross there, the edges could be made lighter (data-landing, S-04); they were left as they are, as the remark asks for the same lines.
- The two places where people drop in from map 27/3, at H-7 and J-9, now lie in the water.
- Until the decorator fills them, the channels and the ten ponds show bare paper.
- The two ways to map 27/3 at E-8 and M-8 are ladders up a solid wall. A fading piece of floor follows the rule for passages, but may suggest a corridor.
- The stub at C-8 has a ladder too, but the brief lists no passage there, so it stays closed.
''')
