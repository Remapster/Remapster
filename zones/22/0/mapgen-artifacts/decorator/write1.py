import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='no-place-names': e['text']="The game map prints no name but the title, so the grounds have none. The one name inside a ground is Pso'Xja (teleport-out.psoxja), from the brief's table of exits. The memory receptacles are not drawn: they are markers (N-02)."
h.append({"id":"psoxja-label","for":["reviewer"],"applies_to":{"box":[998,1126,1115,1180]},"text":"Pso'Xja stands on the floor of the lobe, just right of the spot (1023, 1152), and not on the paper left of it: between this lobe and the Spire's ground are about 72 px, and the name is 78 px wide. It has no arrow and no leader. The spot itself stays free for the marker."})
json.dump(h,open('out/handoff.json','w'),indent=2)
json.dump([{"id":"F003","reply":"fixed","text":"The label Pso'Xja, type door, stands beside the spot, with no arrow and no leader. It is on the lobe's floor, right of the spot, not on the paper to the left: the gap there is about 72 px wide and the name 78 px, so it would cross the Spire's outline or the lobe's. On the floor it is also clear which ground it belongs to.","changed":["teleport-out.psoxja"]}],open('out/replies.json','w'),indent=2)
s=open('out/report.md').read()
s=s.replace("round r0\n","rounds r0 and r1\n",1)
s=s.replace("## Findings\n","## Findings\n- **F003** (r1): fixed. The way out to Pso'Xja has its name, small and pale, on the lobe's floor right of px (1023, 1152). The paper left of the lobe is about 6 px too narrow for it.\n")
s=s.replace("See the first point below.","See the first point below. The reviewer has accepted this and puts the rest to the editors.")
s=s.replace("## Unsure\n","## Unsure\n- The place of the way to Pso'Xja is set by hand and not exact, so its name may be some px off.\n")
open('out/report.md','w').write(s)
