import json
h=json.load(open('out/handoff.json'))
for i,e in enumerate(h):
    if e['id']=='east-hollow-no-water':
        h[i]={"id":"east-hollow-pond","for":["reviewer","cartographer"],"applies_to":{"box":[1266,1022,1297,1046]},
        "text":"Remark hollows-with-water: the hollow at (1279, 1034) is a pond, filled with rm-f-pond (S-03) as water.east-hollow, on the same points as its edge wall-64. It has no second edge line, as wall-64 is the edge. This takes back the older entry east-hollow-no-water, which called it a dry pit. The game map and the 3D view show no water there; the remark says that this counts nothing against it. wall-62 and wall-63 stay pits. The ice floes the remark mentions are not drawn: the pond is about 20 by 15 px."}
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Kamihr Drifts, map 267/0, round r0 (regeneration for the pond in J-8)

## Remarks and findings

- **hollows-with-water** (a remark for the cartographer, the reason for this run): the hollow at (1279, 1034) is a pond now. The cartographer took the pit mark off its edge, wall-64; I filled it with the pond colour, up to that line. The older handoff entry that called it dry is replaced.
- **cave-drops-one-way** (Bev): still done, nothing changed. I looked at all eleven arrows in the preview: each lies over its ledge line, tail in the cave, head on the field. The other cave mouths have none.
- No open findings. F003 (the arrow to Leafallia starts about 10 px beside its road) stays as the reviewer accepted it: an editor placed that label. The handoff has values for an editor; they are not tried in a preview.

The rest is as it was. There are no stairs.

## Unsure

- The ice floes seen on the pond in the game are not drawn. The pond is only about 20 by 15 px, and the remark does not ask for them.
- The pond has no name: neither the game map nor the brief gives one.
- The eleven drops are read from the data; I know of no try in the game.
- The arrows fill the narrow ways almost from side to side. Some heads come within half a px of a wall or just reach its line. Smaller than 0.3 is not allowed.
- The crystal at the tallest spire covers a part of wall-66 and the tip of wall-68.
- The arrow of Outer Ra'Kaznar starts 19 px beside the drawn floor. It was placed by hand, so it stays.
""")
