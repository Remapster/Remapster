import json
p='out/handoff.json'
d=[e for e in json.load(open(p)) if e['id']!='root-shape']
for e in d:
    if e['id']=='decor-nearly-empty':
        e['text']="The game map prints no names here but the title, and draws no landmarks, water or gold buildings. The map has no exits to other zones. So labels.json is empty and the only decor is one arrow in the big hall."
    if e['id']=='hall-one-way':
        e['text']+=" The newer part of E-09 (no arrow where stairs or a ramp in the same hall lead back up, as on 275/5) does not apply: stops.geojson has a drop along both sides of the ledge with no way back, the height map shows no stairs or ramp up in this hall, and the way back up runs outside it, round by the south chamber."
d.append({"id":"root-is-the-cartographers","for":["reviewer"],"applies_to":{"box":[1230,1076,1258,1104]},
"text":"The decorator's root shape (roots, from F002) is taken out, as old-root-shape-out asks, and nothing stands in its place, also no great-root stencil. The root is now wall-15 in the drawing, a closed outline with bare paper inside. The missing decor shape is meant and does not reopen F002."})
json.dump(d,open(p,'w'),indent=2)
open('out/report.md','w').write("""# Decorator, map 275/1, round r0 (regeneration ticket)

**old-root-shape-out, done:** the shape `roots` in the ring's south-east chamber (J-9) is taken out. Nothing stands in its place, also no `great-root` stencil. The preview shows only the cartographer's closed outline (`wall-15`) there, with bare paper inside and floor all round.

Nothing else of the decor changed.

**Checked again: the one-way arrow in the big hall stays.** E-09 now says that a ledge in a hall has no arrow where stairs or a ramp in the same hall lead back up. Here none do: the data has a drop along both sides of the ledge, and the way back up runs outside the hall, round by the south chamber.

**Left out, on purpose**
- Labels: the game map prints only the title, and the brief lists no exits.
- Water, gold buildings: the game map has none.
- Stairs: the sloping corridors are smooth ramps.

**Unsure of**
- The ledge in the big hall: that players can drop there and not climb back is read from the data, not tried in the game.
""")
