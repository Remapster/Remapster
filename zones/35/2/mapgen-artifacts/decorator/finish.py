import json
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='small-one-way-arrows']
for e in h:
    if e['id']=='machines':
        e['text']="The ring on three legs in the light shaft of the main building and in the ten hexagons of the towers comes from the texture and the 3D view. The game map does not draw it. The rings are platforms people walk on, so they have no fill and are open on the side of their ramp. The central ring is a half ring: the outline of the shaft (wall-148) closes its sides."
h.insert(0,{"id":"no-drop-balconies-done","for":["reviewer","cartographer"],"applies_to":{"box":[800,1056,1248,1312]},
"text":"No arrow stands at the six balconies, on purpose, by the remark no-drop-balconies: an unseen wall stops people there. The ledge lines stay and have no gap. The cartographer's handoff gallery-platforms still says that people can drop here; that sentence is wrong and should go."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Decorator, 35/2, round r0

## Remarks
- no-drop-balconies: done. The six red arrows were already out of `decor.svg` when this run began, and I drew no others. In the preview the ledge line of all six balconies is whole.

There were no findings.

## Changed
- `decor.svg` and `labels.json`: nothing.
- `handoff.json`: the entry on the small arrows is out. A new one says why the balconies have none, and that the cartographer's handoff gallery-platforms is wrong.

## Checked
- The new preview, against the game map. The rings fit the light shafts in their new colour. `stops.geojson` lists no drop on this map.

## Left out, as before
- Water: the data and the game map show none.
- Stairs: the slopes are smooth ramps.
- Labels: the game map prints only the title, and there are no exits to other zones.
- The four thick columns of the hall north of the central shaft (F005).

## Unsure
- The game map does not show the rings in the central shaft and the hexagons. They come from the texture and the 3D view.
- In the split halls at G-9, H-9 and I-9 some ledges now thin out to a point where the ramp meets them. The short ones look like small hooks. I take this for the new ledge ends of compose (#282).
""")
