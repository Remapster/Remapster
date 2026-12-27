import json
p='out/handoff.json';H=json.load(open(p))
for h in H:
    if h['id']=='hollow-i7': h['text']="A hollow in the rock, open to the north at (283, 210), runs south under the rock to about (284, 216) and ends there. Only the trim below shows it. The game map does not draw it. Its floor is at -12 to -10. Whether people can walk in is not known: the walkable data is wrong (reached-floor-wrong)."
H.append({"id":"ponds-are-water","for":["cartographer","decorator","reviewer"],"text":"All four patches in the Water table of the brief are ponds, also the three it calls no water. The game map draws each as a small ring with green inside, about 1 to 2 map units south-east of the data, so the table may have looked beside them. Centres in the data (map units): 260,228; 244,220; 372,332; 340,356. Draw them as water, at the place of the data."})
json.dump(H,open(p,'w'),indent=1)
p='out/report.md';s=open(p).read().replace("132/0, r0","132/0, r1")
s+="""
## Round r1

- `handoff.json`: `reached-floor-wrong` now goes to the editor, cartographer and reviewer; the role it named before is not allowed there. **It is still meant for the coordinator first.**
- The trims did not change. The walkable data is the same as in r0, so the cover still does not pass.
- The brief now has a Water table. It calls three small ponds no water, but the game map draws all of them: see `ponds-are-water`.
"""
open(p,'w').write(s)
R={'surveyor','cartographer','decorator','reviewer','editor'}
print([(h['id'],set(h['for'])<=R) for h in H])
