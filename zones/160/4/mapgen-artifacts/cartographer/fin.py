import json
p='out/drawing.svg'; s=open(p).read()
for sep in (' ',' L'):
    a=sep.join("808,961 813,954 812,951 814,947 813,941 808,934".split()); b=sep.join("808,961 813,953 813,942 808,934".split())
    assert s.count(a)==1; s=s.replace(a,b)
open(p,'w').write(s)
h=[e for e in json.load(open('out/handoff.json')) if e['id']!='dark-patch']
for e in h:
    if e['id']=='chamber-ledges':
        e['text']="The short lines with free ends in the chamber (ledge-1 to ledge-4) are ledges of 1.1 to 1.5 yalms, higher on the wall side. They end where the drop fades out; ledge-1 ends on the pond's edge, which carries its drop on to the south. The gap between ledge-2 and ledge-3 at x 860 to 876 is a slope people walk up, left open on purpose. The game map draws none of these ledges."
h+=[{"id":"south-west-pond","for":["decorator","reviewer"],"applies_to":{"box":[803,918,864,990]},"text":"Remark ticket-2026-12-31, W-12: the deep water of the floor data is cut out of the floor. Its edge is the closed line wall-1, without a mark: a pond, no pit. Decorator: fill it with rm-f-pond, along the points of wall-1. This replaces the earlier handoff dark-patch of both roles. The 3D view shows dark gravel and the game map plain ground; by W-12 neither counts here. Between x 805 and 821 and at (861,988) the edge lies on the cave wall on purpose: the strip of floor between them is under 5 px."},
{"id":"pond-rock","for":["decorator","reviewer"],"meant":True,"applies_to":{"box":[822,972,861,996]},"text":"The rock on the south wall, 1.3 to 3 yalms over the pond, is cut off from the chamber on purpose. The data joins it to the chamber only by strips under 5 px wide beside the water, too narrow to draw. It stays floor, as the data has it. The pond's edge is also its ledge; the earlier ledge-t8c133 is gone."}]
json.dump(h,open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write("""# Den of Rancor, map 160/4, round r0 of the run of 2026-12-31

A run for a regeneration ticket, with one remark and no findings.

**Remark ticket-2026-12-31: it holds, and is carried out.**
- Checked: the floor data leaves out 190 square yalms here, and the brief lists the spot under "Hollows with water": deep, 1.2 yalms under the floor beside it. The brief puts the water at -7.0 to -7.4.
- The floor beside it is at about -5 on the west shelf, -4 to -5.7 on the south rock, and -6.9 to -7.1 on the north-east side. So it is a clear hollow on the west and south, and nearly level with the chamber on the north-east.
- Drawn: the water is cut out of the floor along its edge in `walkable.geojson`, with one closed natural wall line, wall-1, and no mark (W-12). The decorator fills it.

**Moved or left out for it**
- Where under 5 px of floor lay between the water and the cave wall, the edge lies on the wall. Small jogs on the west side are straightened.
- ledge-1 now ends on the pond's edge. ledge-t8c133 is gone, as the pond's edge runs along the same drop.
- The handoff dark-patch is replaced by south-west-pond.

All else in the drawing is as it was.

**Unsure**
- The north-east edge has the full wall line that W-12 asks for, though the ground hardly drops there. A lighter line would fit that side better, if an editor wants it.
- The rock south of the pond is now cut off from the chamber in the drawing. It stays floor, as in the data, but it could also be drawn as a rock with bare paper inside.

**Still unsure from the run of 2026-12-27**
- ledge-4 at the south wall drops only 1.1 to 1.4 yalms. It can go if it clutters the chamber.
- ledge-3 ends at x 912. The surveyor has it run to about x 932, but there the step is under 1 yalm.
- The narrowing past the east passage is a gate on map 160/3, placed from a 3D view, so to within a few px.
- A very faint line may cross the floor at the passages in the preview, where compose lays its height tone twice over the join.
""")
