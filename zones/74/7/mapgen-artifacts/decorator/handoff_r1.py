import json
p='out/handoff.json'
h=json.load(open(p))
for e in h:
    if e['id']=='no-exits':
        e['text']="The data has no zone lines on this map: people come and go by teleporter. The map has no opening to the outside on purpose. mapgen places the zone's name for the two teleporters to Alzadaal Undersea Ruins (handoff teleport-names)."
    if e['id']=='teleport-names':
        e['applies_to']={'box':[690,960,1370,1000]}
        e['text']="labels.json is empty on purpose. The names of the teleporters in the west and east chamber, Alzadaal Undersea Ruins (N-02), are placed by mapgen from the list names in exits.json: teleport.teleporter:72 and teleport.teleporter:72-2. They lie on nothing, so they stay where mapgen puts them, a little below the chambers. The game map prints only the zone's title. The platform in the north chamber is a place of arrival, and the data gives no other zone for the two in the great hall, so these three have no name."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
json.dump([{"id":"F004","reply":"fixed","text":"teleport.west and teleport.east are out of labels.json. The preview has the name twice now, once for each teleporter: mapgen's teleport.teleporter:72 and teleport.teleporter:72-2, left where they are. The handoffs teleport-names and no-exits are corrected.","changed":["teleport.west","teleport.east"]}],open('out/replies.json','w'),indent=2)
p='out/report.md'
s=open(p).read()
a=s.index('## Added, not asked'); b=s.index('## As before')
s=s[:a]+"""## Findings
- F004: fixed. My two labels teleport.west and teleport.east are out of labels.json, which is empty again. mapgen places the name Alzadaal Undersea Ruins once for each of the two teleporters itself.

"""+s[b:]
a=s.index('- Whether the editors want'); b=s.index('- Small dark spots')
s=s[:a]+"""- mapgen's two names stand a little below the side chambers, about level with the top of the great hall. They lie on nothing, so I left them, but a player could take them for the hall's platforms.
"""+s[b:]
s=s.replace('round r0 of the run of 2026-12-31','round r1 of the run of 2026-12-31')
open(p,'w').write(s)
