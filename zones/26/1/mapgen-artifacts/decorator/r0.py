import json
p='out/handoff.json'; d=json.load(open(p))
for e in d:
    if e['id']=='no-labels':
        e['text']=e['text'].rstrip()+" The brief and exits.json list no teleport or Elevator to another zone either, so N-02 asks for no name here."
d.append({"id":"shaft-pit-decor","for":["reviewer"],"applies_to":{"box":[954,963,1070,1089]},
 "text":"The brown pit in the ring (W-12, F007) is the cartographer's line and compose's fill. I drew no fill, edge or arrow there. The stair treads end on its line and stay as they were."})
json.dump(d,open(p,'w'),indent=2)
p='out/report.md'; s=open(p).read()
i=s.index('## Drawn')
s='''# Decorator, map 26/1, regeneration run of 2026-12-31, round r0

There were no remarks and no open findings for the decorator. The decor and labels are those of the last run, unchanged; only this report and the handoff are new.

## The ticket (#756)
- W-12, the pit: the cartographer closed the shaft in the ring as a pit, and the preview shows it brown up to its line. It needs no fill, edge or arrow from me. The treads beside it still fit the walls and the planks in the texture.
- N-02, names of teleports and Elevators to another zone: the brief and `exits.json` list none on this map, so there is no name to add.

## Checked
- The preview of the whole drawn area beside the game map, and the ring's shaft beside the texture.
- `stops.geojson` has unseen walls only and no drops, so there is no red arrow.
- `decor-check`, `labels` and `leaders` report nothing. `decor-vs-drawing` could not run, as there is no older drawing in the folder; I compared by eye.

'''+s[i:]
open(p,'w').write(s)
