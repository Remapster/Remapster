import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='drop-middle-wings':
        e['for']=['reviewer','editor']
        e['text']=("drop-middle stays at size 0.5 because of the remark ticket-arrows: move or turn it only if tail or tip still lie on the south wall, otherwise leave it. Both lie on floor, about 4 px clear of the walls. F004 is right that the wings have only about 1 px free on each side, where E-09 asks for about 2. Question for the editors: may drop-middle become size 0.4, like drop-north and drop-south? On the same spot with the same turn that gives about 2 px at the north wall, and both ends stay on floor: width 44.8, height 16, x 1372.78, y 918.45.")
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F004","reply":"question","text":"Not changed. The measurement is right: the wings have about 1 px free on each side. But the remark ticket-arrows says to move or turn drop-middle only if its tail or tip still lie on the south wall, and otherwise to leave it. Both lie on floor, about 4 px clear of the walls: the tail at (1382,926) west of ledge-4, the tip at (1407,931) east of it. A remark goes before a finding. Size 0.4 on the same spot would work, with about 2 px free at the north wall and both ends on floor. May it be made smaller in spite of the remark? The question is in the handoff for the editors too, as drop-middle-wings.","changed":[]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Decorator, map 198/15, round r0 (regeneration ticket)

Nothing in `decor.svg` or `labels.json` changed in this round.

## Remarks and findings

- **ticket-arrows**: checked, and `drop-middle` left as it is. Its tail (1382,926) and tip (1407,931) lie on floor, on the two sides of the ledge, about 4 px clear of the walls. The remark says to leave it in that case. The other red arrows are untouched.
- **g7-shelf-arrow**: kept. `drop-shelf` stands at (904,890), points south and has size 0.35.
- **F004** (the wings of `drop-middle` nearly touch both walls): not changed, answered with a question. The finding is right about the room, about 1 px on each side where E-09 asks for about 2. But it asks for a change that ticket-arrows rules out, and a remark goes before a finding.

## Checked

- The whole preview, and `drop-middle` close up on the map, the walkable floor and the height map. The room round all four red arrows is measured against the drawing.
- The checks of labels, leaders and decor are clean.

## Question for the editors

- May `drop-middle` become size 0.4, like the other two tunnel arrows? It would then have about 2 px free at the north wall, with both ends still on floor.

## Unsure

- The bone huts and fossils are left out, as on the game map. They could help players find their way, if the editors want them.
- I do not know whether the five pits move people to map 198/16. They have no label.
""")
