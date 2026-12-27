import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The six platforms in the hall now have the dot for their device, each where the texture shows it, and nothing else changed. The ways are open and the map follows the data and the game map. Only the subtitle is left, a question for the editors."
d["new"]=[]
d["changes"]=[
{"id":"F002","status":"open","why":"The subtitle still says Map #2 and Beetle's Burrow is nowhere on the map. It waits for the editors."},
{"id":"F003","status":"fixed","why":"All six platforms have a dot of r 2 in rm-f-ink_deco where the texture shows the round device, clear of the ledges and steps. The 1 px shift of device-n and device-s is right: it keeps them off the ledge."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
i=r.index('## Unsure')
open('out/report.md','w').write("""# Review of map 192/2 after the zone review (loop 2, r0)

The ten cells asked for are looked at. Nothing medium or worse is open.

- **F003, devices on the six platforms: fixed.** Each has its dot where the texture shows the device. I judged them by the finding's description of 192/1; I do not have that map here.
- **F002, subtitle: open (low).** The game map says ~Beetle's Burrow~, the finished map says Map #2. The editors decide.

"""+r[i:])
