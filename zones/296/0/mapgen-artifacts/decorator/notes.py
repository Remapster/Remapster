import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='dynamis-names']
h.append({"id":"dynamis-names","for":["reviewer"],"text":"The original names the two ways into Dynamis, Dynamis - Windurst and Dynamis - Windurst [D]. Both names are left out here on purpose (F002): this map lies inside Dynamis - Windurst [D], and neither way exists here. If a later change of the original brings them along again, they go again.","applies_to":{"box":[330,890,1215,1560]}})
json.dump(h,open(p,'w'),indent=2)
json.dump([{"id":"F002","reply":"fixed","text":"Both labels are taken out of labels.json. The brief has one exit here, Windurst Walls, and no marker for either name. The label exit.windurst-walls with its leader and North Auction House are unchanged.","changed":["dynamis-windurst-d","dynamis-windurst"]}],open('out/replies.json','w'),indent=2)
p='out/report.md'; s=open(p).read()
s=s.replace("There were no remarks. In round r0 only what is closed or gone here was taken out; round r1 adds the exit name that finding F001 asks for.","There are no remarks. The run of 2026-12-31 took out what is closed or gone here and added the exit name (F001). This run follows a change of the original and takes out two names that came with it (F002).")
s=s.replace("## Added in r1","## Taken out in this run\n\n- F002: the names Dynamis - Windurst and Dynamis - Windurst [D]. On the original they stand at the ways into Dynamis; this map is Dynamis - Windurst [D] itself and has neither way. Nothing else was changed.\n\n## Added in the run of 2026-12-31")
open(p,'w').write(s)
