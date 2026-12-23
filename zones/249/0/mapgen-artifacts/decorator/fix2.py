import json
p='out/decor.svg'; s=open(p).read()
s=s.replace("M979,1187 L993,1187 M979,1198 L993,1198","M981,1187 L991,1187 M981,1198 L991,1198"); open(p,'w').write(s)
d=json.load(open('out/labels.json')); by={l['id']:l for l in d['labels']}
l=by['shop.orlando']; l['anchor']['map']=[921,1100]; l['label']['offset']=[390-921,-80]; l['leader']['points']=[[-80,-80]]
l=by['warehouse']; l['label'].update(align='right',offset=[549-872,253])
json.dump(d,open('out/labels.json','w'),indent=1)
H=[
("leaders-two-lines",["reviewer"],"The leaders of Orlando's Antiques (room 490) and the Blacksmiths' Guild Salesroom (room 489) each cross two lines: the street's wall and the room's outline. Both rooms lie under terraces inside the street's wall. For room 489 a direct leader from outside cannot avoid it. For room 490 an end in the room's north corner crosses one line only, but its dot then sits on the wall and does not read as the room, so the leader ends in the middle.",[800,1070,945,1205]),
("exit-label-place",["reviewer"],"The game map prints Buburimu Peninsula beside the road, with its arrow in the road, pointing north. The drawn road bends west and ends at (922, 688), so arrow and label stand there, as the common guide asks.",[450,650,1050,830]),
("tent-roof",["reviewer"],"The tent's landmark is its roof, closed all round as on the game map. It lies over the outline that is open at doors _6xu and _6xv.",[1124,1140,1178,1173]),
("bay-water",["reviewer"],"The water fills the whole bay to the drawn shore, as the game map and the texture map show. water.webp has flagged water only in part of it; the rest is a gap in that data.",[790,1157,1232,1645]),
("inn-one-leader",["reviewer"],"The game map has two leaders from Sailors' Stay, one to each storey of the inn. Both storeys are room 491 with one outline, and a label holds one leader, so there is one, to the upper storey.",[1052,972,1108,1100]),
("hill-lines-left-out",["reviewer"],"The game map's outlines of the high ground round the town are not in the decor either: see the cartographer's hill-outlines in the brief.",[730,810,1280,1240])]
json.dump([dict(id=i,**{'for':f},text=t,applies_to={'box':b}) for i,f,t,b in H],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Mhaura, map 249/0, decorator, r0

No feedback and no findings this round.

## Drawn
- Water: the whole bay, in the city wash, up to the drawn shore.
- Landmarks: the gold tent of the Sea Travel Agency, the moored boat, the two halves of the Main Gate.
- Decorations: three rowboats on the quay (texture map only) and the inn's counter.
- Labels: all eight names of the game map and the exit. The names west of the town stand in one column, so some moved sideways.

## Unsure
- `exit-label-place`: the exit label stands at the end of the drawn road, not where the game map prints it.
- `leaders-two-lines`: two leaders cross two lines each.
- `inn-one-leader`: the game map has two leaders for the inn, this map one.
- `hill-lines-left-out`: the game map outlines the hills; the floorplan and the decor do not.
""")
