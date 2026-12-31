import json
p='out/decor.svg'; s=open(p).read()
for a,b in [('x="625" y="1138" width="112" height="40"','x="640.4" y="1145.35" width="72.8" height="26"'),('x="759" y="1129" width="112" height="40"','x="774.4" y="1136.35" width="72.8" height="26"')]:
    assert s.count(a)==1; s=s.replace(a,b)
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='west-pool-dry']
for e in h:
    if e['id']=='one-way-drops':
        e['text']="Both diagonal ledges have a one-way arrow, from the middle chamber down to the low tunnels, now at 0.65 of its size (L-06), so that the head lies in the pond at the foot with water round it. Measured: the floor runs open to the edge, then the rock falls from about -10 to -20. stops.geojson lists both as drops of 9.9 and 9.7 yalm, down to the same sides the arrows point to, with a way back round; a drop in a tunnel keeps its arrow all the same (E-09). Nobody has tested them in the game itself. The game map shows neither ledge nor arrow."
h.insert(0,{"id":"ponds","for":["reviewer"],"applies_to":{"box":[456,738,1350,1313]},"text":"Six ponds, on purpose (hollows-with-water, W-12, S-03): D-9, E-9, F-9, I-6, J-9 and the small pool in D-10. Each is filled with rm-f-pond exactly up to the cartographer's closed line (wall-10, wall-21 to wall-25), which is its edge, so the decor adds no edge of its own. The game map tints only the one in D-9, and neither the texture nor the 3D view shows the water: the floor data decides. This takes back the older handoff west-pool-dry and finding F005. The dark ground east of the pond in D-9 stays floor, as the cartographer's west-shelf says."})
json.dump(h,open(p,'w'),indent=2)
open('out/report.md','w').write("""# Sea Serpent Grotto, map 176/3: decorator, r0 of the regeneration for hollows-with-water

No remarks and no findings for the decorator. The work follows hollows-with-water, a remark to the cartographer, and the cartographer's handoffs.

## Changed

- Six ponds are filled with the pond colour, each up to the cartographer's line: the hollow and low tunnel in D-9, those in E-9, F-9, I-6 and J-9, and the small pool beside the ramp in D-10. This takes back F005, which had left the hollow in D-9 without water.
- The two one-way arrows are smaller, 0.65 of their size. At full size their heads came close to the far shore of the new ponds.

## Looked at and kept

- The six stair lines on the planks at x 512 to 537: they still match the planks.
- No labels: the game map prints no names, and no exit leads to another zone.
- No other landmark or decoration: the game map shows none.

## Unsure

- The game map tints only the pond in D-9. The other five rest on the floor data alone.
- The cartographer's question west-shelf is still open for an editor: does water also stand on the low dark ground east of the pond in D-9? It is drawn as floor.
- Nobody has tested in the game itself that people can drop down at the two arrows.
""")
