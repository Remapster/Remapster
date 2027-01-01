import json
p='out/handoff.json'
h=json.load(open(p))
for e in h:
    if e['id']=='no-drop-arrow':
        e['text']+=" The outer walls of the low court are now pale (remark ticket-2026-12-31); the ledge stays in full colour, and nothing of the decor lies in the court."
h.append({"id":"dark-stub-at-pale-walls","for":["reviewer"],"text":"For compose, not the drawing: where the two pale side walls of the low court meet the ledge, at (971, 930) and (1077, 930), the preview shows a dark stub about 2 px high on top of the ledge. In preview/map.svg it is the small corner piece that compose adds to wall-ted8fb and wall-t95e85 at the shared end point: it also runs up along the pale wall, in full colour. It is hard to see at normal size, and may be on the other maps of the zone with the same pale walls.","applies_to":{"box":[966,924,1082,936]}})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
