import json
p='out/handoff.json'
h=json.load(open(p))
for e in h:
    if e['id']=='isle-south-pool':
        e['id']='east-shore-south-pool'
        e['text']=("The ground east of the south pool is real floor: people cross the pool by boat (remark east-shore-full-lines). Its rock wall wall-8 and its shore wall-17 have full strength, no longer paler; the shore stays the thin line of a pond. No line or floor joins it to the rest of the map on foot, and that is meant. Draw no sign for the crossing now; one comes later. This takes the place of the old entry isle-south-pool and of what the surveyor's pool-south says of this ground.")
    if e['id']=='climb-walls':
        e['text']=e['text'].replace("The two spots need a sign for the vines to make sense.","About a sign there: E-09 (2026-12-28) asks for the red two-way arrow at a climb, while the settled finding F001 of 2026-12-27 took such arrows out here. The rule is the newer of the two; the drawing has only the ledges.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
