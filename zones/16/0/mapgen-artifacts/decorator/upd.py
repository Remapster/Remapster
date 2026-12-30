import json
p='out/labels.json';d=json.load(open(p))
d['labels'][0]['note']="exits: Spire of Holla. The game map prints no name. Moved from right of the Spire, where it stood 151 px from its arrow, to beside the arrow (N-10); the short arrow lies in the drawn way, as the Spire fills the ground past its end"
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
p='out/handoff.json';h=json.load(open(p))
for e in h:
    if e['id']=='exit-arrow-in-way':
        e['text']="The exit arrow is short and lies in the drawn way, not past its end: the Spire stands right there and would lie under the arrow. The label stands left of the arrow, between the Spire's platform and the island; before this run it stood right of the Spire, 151 px from the arrow."
        e['applies_to']['box']=[1170,990,1460,1088]
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Decorator, map 16/0, r0

There were no remarks and no findings for the decorator. The run is for the remark openings-are-pits, which is the cartographer's: the seven openings are now brown pits. None of the decor lies on them, and the sign in the large one stands on its light platform.

- Changed: the exit label, Spire of Holla. It stood right of the Spire, 151 px from its arrow and without a leader. It now stands left of the arrow, close enough to need none (N-10).
- Unchanged: decor.svg. The Spire of Holla on its platform is the only landmark on the game map. The small structure in each of the three gate ends is a decoration.
- Water: none. The game map and the data show none.
- Labels: only the exit. The game map prints no name on the islands.
- Stairs: none on the walkable floor. The low step at the foot of the Spire is left out.

## Unsure

- The exit label could go back to the right of the Spire, if it should read as the name of the tower rather than of the exit.
- The three gate end signs can go if the map should show only what the game map shows.
- The spots of dead plants on the islands are left out, as the game map does not show them.
""")
