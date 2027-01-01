import json
p='out/handoff.json'
h=[e for e in json.load(open(p)) if e['id']!='remnants-door-exit']
for e in h:
    if e['id']=='no-arrow-at-ledge':
        e['text']="No red arrow at the drop to the south terrace, on purpose: the remark no-drop-low-hall says nobody can drop there, and stops.geojson has an unseen wall along the whole ledge. F004 is withdrawn. The surveyor's older note south-terrace-drop in the brief still counts the terrace as reached; that is out of date."
    if e['id']=='terrace-out-of-reach':
        e['for']=['reviewer']
        e['text']="Decided by Akaden on 2026-12-31 (ticket-2026-12-31), which answers F008: the outer wall of the south terrace, wall-t9d5eb, is pale on purpose. The ledge, the walls of the hall and the two free pillars wall-t7c7a7 and wall-t114b5 keep full lines, as the ticket asks for the outer walls only. The decor has nothing on the terrace."
h.append({"id":"remnants-door-name","for":["reviewer"],"applies_to":{"box":[1008,920,1244,980]},
"text":"The door at (1024,960) has the small pale label door.zhayolm-remnants beside the stair hall, type door and without an arrow, as its note says for 72/2, 72/3 and 72/4 too (N-02). It came so from master and replaces the exit label and arrow of F007. The name is on the map twice on purpose: place.zhayolm-remnants tells which map this is (F003)."})
json.dump(h,open(p,'w'),indent=2); open(p,'a').write('\n')
open('out/report.md','w').write("""# Decorator, map 72/1, round r0 (regeneration)

## The ticket
- ticket-2026-12-31: nothing to change in the decor or the labels. The cartographer's drawing already has the outer wall of the south terrace pale, and the preview shows it so. The ledge and the walls of the hall are full, and the decor has nothing on the terrace.

## Remarks
- no-drop-low-hall: still followed. No arrow at the ledge, and its line has no gap.
- platform-stencil: still followed. The stencil `teleporter-aht-urhgan` stands upright, 20 px square, with its middle at (982, 1098), (1066, 1098) and (1024, 1125). The six old shapes are out.

## Findings
- None open for this role. F008 was for the editors, and Akaden's decision answers it.

## Unchanged
- decor.svg and labels.json are as I got them: six stair lines, four hall pillars, three platforms, two labels.
- The door to Zhayolm Remnants now has a small pale name without an arrow, as it came from master. My handoff still described the older exit label with its arrow; I replaced that entry.

## Unsure of
- The two free pillars on the terrace keep full lines beside the pale wall, as the ticket names the outer walls only. F008 had listed them too. Whether the Remnants maps do the same I cannot see from here.
""")
