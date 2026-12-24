import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({"K-9":"southern Cannonry now as large as the tower, walls and ramp sides meet it","L-9":"gun ports and outer wall meet the new edge, leader right"})
d['summary']="A clear map, close to the game map, on which every place can be reached and read. All faults for the cartographer and the decorator are put right and nothing new came with it. Only the hull's cornered curve is left, a blemish for compose."
d['new']=[]
c=lambda i,s,w:dict(id=i,status=s,why=w)
d['changes']=[
c("F001","fixed","Both circles meet the deck walls, the ramp's sides and the gun ports, and cover the loose bends. 31 px instead of 29 is right, as the bends lie up to 30.4 px out."),
c("F002","fixed","Both openings show about 9 px clear between the line ends, with no dash in them, so they read as ways in."),
c("F003","fixed","The lab's west wall now runs to the wall at y 998 and to the one at y 1050; the bare patch is closed off."),
c("F004","fixed","Only the round line shows at all four consulates and at the President's Office; no floor lies on the paper and the walls by the steps still join."),
c("F005","fixed","The name is in the type region, stands clear of the arches and the lifts, and reads as well as the President's Office."),
c("F006","open","The hull's west end still has the same corners in map.svg, while decor.svg has smooth arcs. It waits for compose.")]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Report, review r1 of map 237/0

F001 to F005 are fixed. F006, the hull's cornered curve, is low and waits for compose. No new findings.

Unsure of, for the editors:

- **Lifts without a label.** E-10 asks for "Elevator", but the smallest type is 88 px wide and the free hall about 75 px. I raised no finding.
- **Exit arrow.** The corridor is open at both ends and only the south one has the arrow. The data does not say which end is meant.
- **Cid's Lab** is named in the hall before the lab, not at the game map's place, as a leader from there would cross the furnace.

Checks: the seven ways reach calls closed by ink are where the wall walks and the ramps end at a gold building, which hides what is in it (R-06). The islands are those handoffs call meant. The doors with no line are under gold or at the lifts; the wall through _6l5 is on the storey below.
""")
