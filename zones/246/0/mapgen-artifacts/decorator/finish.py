import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='shop-leaders':
        e['text']=("The dots of Duty-Free Shop (1012, 1037) and Chocobo Stables (1206, 1018) stand in the middle of their shops, as F025 asks (N-11). "
        "Both names and the leaders outside the rooms are where they were. The leader of the stables runs level to (1228, 1018) before it slants, so that it keeps clear of the room's corner (F022). "
        "Both leaders cross the dashed outline of their room (wall-31, wall-30) and the south side of the bridge, which is a double line there. Every way south crosses both lines.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
json.dump([{"id":"F025","reply":"fixed","text":"The dot of shop.dutyfree is now at (1012, 1037), that of shop.stables at (1206, 1018). Offsets and leader points changed by as much as the anchors moved, so both names and the leaders outside the rooms are where they were. The leader of the stables runs level to (1228, 1018) and goes on from there as before; it still crosses the room's east side at (1248, 1038), 12 px from the corner (F022).","changed":["shop.dutyfree","shop.stables"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write('''# Port Jeuno, decorator, round r0

## Finding
- **F025**: fixed. The dots of Duty-Free Shop and Chocobo Stables stand in the middle of their shops, at (1012, 1037) and (1206, 1018). Both names and the leaders outside the shops are where they were.

## Remarks
- **ships**: kept as it came. The four airships and the names on their decks have the places and directions the remark gives.
- **labels-larger-again**: kept. Both Air Travel Agency and the four city names have the size and line breaks the remark gives; the city names stand where **ships** puts them.
- **terminal-counters**: kept. Four counters in each of the eight terminal rooms.

## Changed
Only the anchors, offsets and leader points of those two shops in `labels.json`. `decor.svg` is as it came. The outlines of both shops are now dashed in the floorplan; that is the cartographer's work and needed nothing else from the decorator.

## Checked
- `svgq.py labels`: all 13 labels are clear, and the boxes of both shop names are the same as before.
- `svgq.py decor-check`: nothing to report.
- The preview of the whole map, and the bridge and the docks close up.
- F004, F005, F011, F016: their labels are unchanged.

## Unsure
- `svgq.py leaders` still reports both shop leaders: each crosses its room's outline and the bridge's double south line, one line more than the style guide allows. No way south avoids that, and the names are to stay where they are.
- From earlier runs: the game map does not colour the sea round the port, so it is not drawn.
- From earlier runs: Lower Jeuno stands about 80 px from its arrow, to keep clear of the arcs.
''')
a=json.load(open('scratch/labels.start.json'))['labels'];b=json.load(open('out/labels.json'))['labels']
print([y['id'] for x,y in zip(a,b) if x!=y],len(a)==len(b))
