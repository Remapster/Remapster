import json
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='trail-1-not-carried']
for e in h:
    if e['id']=='crystals-mushrooms-gone': e['text']=e['text'].replace('are taken out in this run','were taken out in an earlier run')
h+=[
{"id":"abyssea-maw-gone","for":["reviewer"],"meant":True,"applies_to":{"box":[1235,960,1585,1030]},"text":"The name Abyssea - Vunkerl of the original, with its leader, is left out on purpose. The brief's exits and markers for this zone have no maw at (1245, 1023), only the one at H-11. The leader also ran along the red arrow at wall-61. The 3D view cannot tell, as it shows no maw anywhere."},
{"id":"maw-to-jugner-forest","for":["reviewer"],"meant":True,"applies_to":{"box":[955,1360,1155,1445]},"text":"The name at the maw in H-11 is Jugner Forest and links to zone 104, as the brief's table of exits has it. The label that came in from the original said Jugner Forest [S] and linked to 82, this map itself. Its id is now teleport.maw_past_right:104, its place is the same."},
{"id":"tree-43-moved","for":["reviewer"],"applies_to":{"box":[1234,1242,1262,1308]},"text":"tree-43 stood on the new ledge-326. It now stands north-west of it, its foot at (1248, 1272), clear of ledge, rock and river and near a tree of the game map. tree-44 stays: its tip is about 6 px clear of the end of ledge-327."}]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F007","reply":"fixed","text":"tree-40 is now the stencil pine-1, 24 px wide, with its foot at (903, 1420), as the remark tree-off-the-gate gives it. The whole tree stands above the gate, clear of wall-55, of the end of ledge-324 and of the rock wall to the west.","changed":["tree-40"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Decorator, map 82/0, round r0

For the regeneration ticket. One remark was new and one finding was open, both about tree-40.

- tree-off-the-gate and F007: done. tree-40 is pine-1, 24 px wide, its foot at (903, 1420), clear of the gate, ledge-324 and the rock wall. No tree has the old stencil conifer any more.
- palisade-one-way-arrows, gone-logs, stone-crossings-one-way, batallia-line-break: done in the last run, looked at again, unchanged.

Also changed, without a remark:
- tree-43 (J-10) stood on the new ledge-326, as the cartographer's handoff says. It moved about 35 px north. tree-44 is clear of ledge-327 and stays.
- Two names had come in from the original and are wrong in this zone. The maw at H-11 leads to Jugner Forest (104), so its name lost the [S] and its link is now 104. The name Abyssea - Vunkerl (J-8) is out: this zone's exits and markers have no such maw.

Unsure of:
- Abyssea - Vunkerl: this rests on the lists of exits and markers alone. The 3D views show no maws, so they cannot confirm it.
- Spore Hollow stays out as part of the closed land, though this game map prints it. If the editors read it as the name of the valley of L-6, it can come back there.
- J-10: the gap between the two ends of the river is only about 6 px wide, so the red arrow touches the shore lines.
""")
