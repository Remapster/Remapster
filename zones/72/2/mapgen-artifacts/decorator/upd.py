import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='no-arrow-north-ledge':
        e['text']="The north ledge has no red arrow, and this is meant: remark no-drop-north-ledge says that an unseen wall stops people there, and stops.geojson shows the same wall. F003 and the note north-drop no longer hold on this point. The ledge line stays whole. The terrace beyond it has pale outer walls in the drawing (ticket-2026-12-31), and the decor puts nothing on it."
    if e['id']=='arrapago-remnants-door':
        e['text']="The small name beside the south door was added in the run of 2026-12-31, asked for by no remark, and is unchanged. The brief lists the exit to Arrapago Remnants at (1028, 1098), set by hand, and N-02 wants the zone's name beside such a place. I took it for a teleport, as the corridor behind the door is shut; so it has no exit arrow. The name stands twice on the map. If once is enough, take this one out."
h.append({"id":"pale-wall-feet","for":["reviewer","cartographer"],"applies_to":{"box":[966,924,1082,936]},"text":"In the preview the pale wall wall-t9f1eb has a short dark piece of about 3 px at each foot, at (971, 930) and (1077, 930), where it meets the ledge. It shows only when enlarged. I did not look for the cause; it is in no shape of the decor."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
