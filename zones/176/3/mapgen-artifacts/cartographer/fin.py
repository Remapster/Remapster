import json
p='out/drawing.svg'; s=open(p).read()
for a,b,m in [('1328,1175','1348,1149','1342,1157'),('507,1325','524,1294','515,1311')]:
  n=s.count(f'L{a} L{b}'); assert n>=2,n
  s=s.replace(f'L{a} L{b}',f'L{a} L{m} L{b}')
open(p,'w').write(s)
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='dark-patches']
for e in h:
  if e['id']=='west-pool-cut':
    e['text']="The deep hollow and the low tunnel going west from it hold water: a pond and no pit (W-12, hollows-with-water). wall-10 is its closed edge, unmarked, in its old place and size, with no floor inside. Decorator: fill it up to that line with the pond colour, rm-f-pond (S-03). This takes back what older handoffs said about a dry pit here and about drawing no water; findings F004 and F005 are out of date on this. The 3D view does not show this water, so its bare rock says nothing against it. The edge is a full wall, as an unseen wall runs along its east rim."
  if e['id']=='two-drops':
    e['text']="Both diagonal lines are drops of about 10 yalm from the middle chamber (near -10) to the low tunnels (near -19.7), now with a pond at the foot of each. The game map has no line there. By the floor data nobody walks up; the data has both as drops people can take, with another way back. Not tried in the game."
  if e['id']=='boulders':
    e['text']+=" The pond beside each boulder ends on that line, and its lighter shore line goes on from the open end."
B=["decorator","reviewer"]
h+=[
{"id":"wade-ponds","for":B,"applies_to":{"box":[619,738,1350,1212]},"text":"Four more hollows of the brief's table \"Hollows with water\" are ponds now, with no floor inside: wall-21 (E-9), wall-22 (F-9), wall-23 (I-6), wall-24 (J-9). Decorator: fill each up to its line with rm-f-pond (S-03). This takes back the older handoff dark-patches, which kept them as floor; the game map shows plain ground there, but the data decides (W-12). Their edges are the lighter shore line (S-04, data-landing) and no wall, on purpose: the data has no unseen wall there, and the walker gets on foot to small dry spots in the middle of the ponds in E-9 and F-9. Each is drawn as far as the dark gravel bed. The steep face under the two ledges and the narrow shelf along the wall in I-6 and J-9 are not drawn apart, so the pond runs up to the ledge or wall line; small dry spots in the water are left out."},
{"id":"deck-pool","for":B,"applies_to":{"box":[509,1284,526,1313]},"text":"wall-25 is the small pool of the brief's table in D-10, between the ramp and the cave wall, about 10 px wide. Decorator: fill it with rm-f-pond. Its west side is where the water in the data stops at a straight cut (x 512); the picture shows no shore there."},
{"id":"west-shelf","for":["editor","reviewer","decorator"],"applies_to":{"box":[511,1144,571,1208]},"text":"The low dark gravel east of the pond in D-9 stays floor, with no water. The brief lists water there (149 yalm²) but not among the hollows, the game map shows pale floor, and hollows-with-water puts the pond's edge at wall-10. The bed looks like those of the four ponds in wade-ponds. Question for the editor: does water stand here too in the game?"}]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Report, 176/3

## This run, round r0

- **hollows-with-water, done:** the hollow in D-9 is no pit any more. The mark is off wall-10; the line keeps its place and size, with no floor inside. The handoff asks the decorator for the pond colour and takes back the dry pit.
- **More ponds, beyond the remark:** the brief now lists hollows with water in four more places and by the ramp in the deck chamber, and W-12 makes each a pond. They were floor. Now each has a closed edge and no floor inside: E-9 (wall-21), F-9 (wall-22), I-6 (wall-23), J-9 (wall-24) and D-10 (wall-25).
- Their edge is the lighter shore line, not a wall: the data has no unseen wall there, and shows people getting through the water in E-9 and F-9. The ways past them on dry floor stay open.
- wall-3 and wall-13 each have one more point, where a pond meets them; they move by less than half a px. All else is as it was.

## The drawing

- **Walls:** taken from the outline of the rock in the height map, simplified, instead of the traced lines. All natural, but for the two short pieces at door _4w7.
- **Added beyond the game map:** the way south to its dead end, door _4w7, the deck chamber, and the five ponds above.
- **Drops:** the two rock faces of about 10 yalm, a short bank beside the pond in D-9, the south side of the ramp, the steep foot of two boulders.
- **Left out on purpose:** the edges of the low wooden stages, small rocks and lips at the walls, holes in the deck, bunks, level-1 piece P33, low banks, small dry spots in the ponds.
- **Floor:** natural, except the wooden deck. None in the ponds.

## Unsure

- The four large ponds rest on the data and the style guide alone. The game map shows plain ground there, and no editor has named them on this map.
- Whether the dark gravel east of the D-9 pond holds water too. It looks the same, but the remark sets the edge at wall-10, so it is still floor. Asked in the handoff.
- Whether the pool in D-10 is worth showing: it is only about 10 px wide, and its west side is a straight cut in the data.
- Whether people jump down the two 10 yalm drops (a red arrow, E-09). The data says they can.
- Whether people get to the low ground south-east of the deck. The data says no; drawn as plain floor.
""")
