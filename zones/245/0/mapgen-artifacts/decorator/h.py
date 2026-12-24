import json
def h(i,f,t,b): return {"id":i,"for":[f],"text":t,"applies_to":{"box":b}}
json.dump([
h("overhead-bars","reviewer","The thin brown lines between the towers, over the walkway and across the south gate are arches overhead, which the game map draws. People walk under them; they are not walls.",[740,948,1096,1494]),
h("tower-rings","reviewer","The tower rings and the arcs follow the game's data, so they lie up to about 40 px from where the game map prints them. They stop at the street and the ways, where no floor is hidden by them. The gap in the Residential arc is closed by a smooth line.",[920,232,1710,800]),
h("exit-arrows","reviewer","The arrows of Upper Jeuno and Port Jeuno start outside the tower's outer ring, as on the game map and as F027 asked, so they stand away from the ends of their ways.",[1000,490,1470,772]),
h("indoor-flight","reviewer","The flight from the inn down to the Tenshodo hall, about (1277,925), is not drawn: it lies wholly inside a passage behind doors (F-08).",[1257,880,1301,951]),
h("no-water","reviewer","The brief lists water at (612,854) to (1038,1472), west of the street. The game map shows plain ground there, so none is drawn.",[612,854,1038,1472])],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Decorator, map 245/0, r0

## Remarks
- fountain-basin: the fountain stands over its basin at (1100,814), a five-sided basin with paper inside, as the texture shows it.
- kshama-counter: a counter in Gems by Kshama, from (1037,1209) to (1025,1230), where the texture shows it, between the shop floor and the strip.
- lower-auction-house: the leader runs level at y 930, clear of the Chamber, and ends inside the strip at (1097,930). The strip has a thin outline. The Chamber's gold carries only its own label.
- rolanberry-label: the arrow starts just past the end of the road and follows its direction; the label stands west of it, clear of the road.
- stable-stalls: the two stall lines end on the room's outline.

## Drawn
Tower rings, the Residential arc and the tower wall west of it, the plinth in the crossing, the fountain and hedge, the Chamber's gold, the arches overhead, eight flights of stairs, the awnings before the walkway, three planters.
Names not printed on the game map: Tenshodo HQ and Aldo's Room, from the brief.

## Unsure
- The arches are thin solid lines across the street. They could be read as steps or low walls.
- The awnings at (866,1308) to (886,1343) are filled with paper, though people walk under them.
- Which tower lines are true: they follow the data, not the game map, by up to about 40 px. Between (1130,556) and (1368,697) the arc is my own smooth line.
- The leader of Gems by Kshama crosses the counter, and the leader of Holy Owen's Square crosses the hedge and the wall. Waag-Deeg's leader crosses the outlines of both stacked rooms.
""")
