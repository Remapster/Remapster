import json
p='out/handoff.json';h=json.load(open(p))
for e in h:
    if e['id']=='threshold-no-label':
        e['id']='threshold-label'
        e['applies_to']={'box':[1445,1255,1615,1344]}
        e['text']="The way out to Southern San d'Oria at (1458, 1271) now has its name, small and pale (type door, N-02), as remark ticket-2026-12-31 asks; this is meant to settle F001. The street under the word Eastgate has no room for it, so it stands just outside the wall, with a leader to the spot. The leader crosses the closed wall on purpose: there is no gate there. The spot is set by hand and not exact."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
