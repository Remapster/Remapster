import json
p='out/handoff.json'
h=json.load(open(p))
h.append({"applies_to":{"box":[960,1386,978,1404]},"for":["reviewer"],"id":"stern-step-plain",
"text":"The last step at the wreck's stern, about (968, 1395), has no stair lines on purpose (remark ticket-2026-12-31): the remark says the wrecks of the other maps have none there. The two flights to the bow deck and the one to the stern deck stay."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/report.md'
t=open(p).read()
a,b=t.index('# '),t.index('Drawn:')
t='''# Ilrusi Atoll, map 55/6: decorator, regeneration ticket of 2026-12-31, round r0

Remarks:
- ticket-2026-12-31, the short flight on the last step of the wreck's stern: done, stair-10 and stair-11 are taken out. The step is plain floor now.

There were no findings. Nothing else is changed.

'''+t[b:]
def r(x,y):
    global t
    assert x in t,x
    t=t.replace(x,y)
r("three flights of stairs and a short one at the stern.","three flights of stairs, two to the bow deck and one to the stern deck.")
r("- Whether the short flight at the wreck's stern is drawn on the same ship on the other maps.\n","- I cannot see the wrecks on the other maps. That they have no stairs at the stern I take from the remark.\n")
open(p,'w').write(t)
