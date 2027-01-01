import json
p='out/handoff.json'
h=json.load(open(p))
for e in h:
    if e['id']=='no-arrow-at-court':
        e['text']+=" The outer wall of the court is pale since ticket-2026-12-31; nothing of the decor lies on the court, so the decor has nothing to make pale."
h.append({"id":"dark-ends-at-court-wall","for":["reviewer","cartographer"],"applies_to":{"box":[964,1110,1084,1124]},"text":"In the preview, zoomed in 5 times, the pale outer wall of the court begins with a dark end about 3 px long at (971, 1118) and (1077, 1118), right under the ledge. It is hard to see at normal size. Nothing of the decor lies there. Perhaps it comes from the way the full and the pale line meet; if so, the other maps of the zone may have it too."})
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False)
