import json
h=json.load(open('out/handoff.json')); e={x['id']:x for x in h}
e['sunken-end-west']['text']=("The curved north end lies 4.5 yalms below the hall and nobody gets there (remark lower-ends-unreached: an unseen wall along the ledge stops people on both sides). "
 "Its outer wall, wall-18, is pale on purpose (data-unreached, F-03). The ledge ledge-t4abaa and the hall's walls keep full strength, and the floor stays. "
 "The game map does not draw the ledge; it is meant. Since nobody can drop down, no red arrow belongs across it (E-09): one-way-hall-nw of the last run should go.")
e['sunken-end-east']['text']=("The same shape and the same unseen wall as sunken-end-west; the pale outer wall is wall-20, the ledge ledge-t7ff53. No red arrow here either: one-way-hall-ne of the last run should go.")
e['narrow-doorways']['text']=("Twelve doorways, 4 yalms (6.4 px) wide in the data, are drawn as one thin wall with 10 px between the end points, so 7 px stay clear (F001). The real wall there is about 3 yalms thick; two lines would run together at this scale. "
 "The game map leaves the doorways out. Only four of them have a door in the data; svgq doors says 'no line' at these four, because the wall ends now lie just outside its search strip. They are open as meant.")
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
ch=[f'wall-{i}' for i in range(1,17)]+['wall-tbe64c','wall-t9263b','wall-t6a3b3','wall-tea7b8']
json.dump([{"id":"F001","reply":"fixed","text":"All twelve doorways now have 10 px between the end points, centred on the same spots, so 7 px stay clear (true width 6.4 px). 9 px would need half px, as the centres lie on whole px (M-02). Nothing else about these walls changed.","changed":ch}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write('''# Zhayolm Remnants, map 73/2: cartographer, round r0 (regeneration ticket)

The drawing of the last run stays, with two changes.

## Remarks
- lower-ends-unreached: done. The two walls are split at the points the remark names. The outer walls of the curved lower ends are pieces of their own with `data-unreached="1"`: wall-18 in the west, wall-20 in the east. The hall's walls (wall-t4abaa and wall-17, wall-t73642 and wall-19) and the two ledges keep full strength. The floor stays.
- The ticket's reason (#323) asks about the same spot. The remark says that the floor stays, so it is not taken out; the paler lines show that nobody gets there.

## Findings
- F001: fixed. The twelve doorways have 10 px between the end points instead of 8, so 7 px stay clear.

## Checks
- `lint` finds nothing. `reach` names the main floor and the two lower ends, all three meant. `drops` finds none beside walked floor without a line near it.
- `doors` says "no line" at the four doors of the data: the wall ends lie just outside the strip it searches. In the preview all four are open.
- In the preview the pale walls end on the ledge without a gap.

## For the decorator
- The red one-way arrows of the last run (one-way-hall-nw, one-way-hall-ne) say that people can drop down. By the remark they cannot, so the arrows should go. That is in the handoff.

## Unsure
- The east end was not walked in the game. The remark and `stops.geojson` treat it like the west one.
- F002 says that map 73/7 has the same hall with a red arrow across its ledge. If it is the same place, W-05 carries the tries in the game over to it. I cannot see that map from here; an editor may want to look.
''')
