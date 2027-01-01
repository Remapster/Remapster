import json
h=json.load(open('out/handoff.json'))
T={
"decor-as-original":"decor.svg is the original's (234/0) as the run placed it, unchanged this round. The game map of this map draws the same gold buildings, towers and stairs. The four gone exits need no decor and have no exit label or arrow.",
"names-from-original":"The game map of this map prints no names inside the town. Ore Street, Depot, South Gate and South Auction House are the original's, kept by T-03; 'gamemap: printed at' in their notes means the original's game map.",
"leaders-as-original":"svgq leaders lists one leader: South Auction House crosses three lines. It is the original's, left as it is.",
}
for e in h:
    if e["id"] in T: e["text"]=T[e["id"]]
h.append({"id":"bastok-mines-name","for":["reviewer","editor"],"applies_to":{"box":[1409,1003,1680,1048]},
"text":"The name Bastok Mines (type door, no exit arrow) is a difference from the original, which has Dynamis - Bastok there. Its place comes from the brief's table of exits, set by hand and not exact. The data has no zone line for it and does not say whether players leave here or only arrive. If they only arrive, N-02 wants no name: then take out door.bastok_mines. The two names of the ways into Dynamis are left out here on purpose and must not come back with the next update from the original."})
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([
{"id":"F001","reply":"fixed","text":"Both labels are out of labels.json, with their leaders and dots. Nothing else changed for it.","changed":["door.dynamis","door.dynamis_d"]},
{"id":"F002","reply":"fixed","text":"Added \"Bastok Mines\", type door, no exit arrow, east of the court where door.dynamis stood. The dot is at 1446,1031 on the court's floor, 27 px from the marker and about 32 px from the north and east walls; the leader crosses the east wall only. Nothing in my files shows whether the spot is a way out or a place of arrival only, so I followed the brief's table.","changed":["door.bastok_mines"]}],
open('out/replies.json','w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write('''# Decorator, map 186/0, round r0

This map is an alternate of 234/0. Two findings, no feedback.

- **F001, fixed:** the names "Dynamis - Bastok" and "Dynamis - Bastok [D]" are gone, with their leaders and dots. They mark ways into Dynamis, which this map does not have.
- **F002, fixed:** "Bastok Mines" now names the way out in the Mog Court. It is small and pale, without an arrow, and stands east of the court with a leader.
- **Unchanged:** `decor.svg` and the other four names.
- **Checks:** all 5 labels are clear. The leader and decor checks list only what the approved original has too.

## Unsure

1. The place of the way out was set by hand and is not exact. The data does not say whether players leave there or only arrive. If they only arrive, the name should go (N-02).
2. The texture shows stairs at the west end of the sunken Ore Street (976 to 1011, 722 to 749). The original draws none, so none were added.
''')
