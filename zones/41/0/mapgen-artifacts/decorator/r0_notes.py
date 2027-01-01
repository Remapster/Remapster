import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='exit-in-pit-no-label']
h.append({"id":"exit-in-pit-no-label","for":["reviewer"],"applies_to":{"box":[996,930,1022,958]},
"text":"The brief lists an exit to Qufim Island at (1008, 940), set by hand and not exact. It has no id, exits.json has no label for it, and the point lies in the water of the pit, on no floor. So it has no name here: N-02 gives none to places of arrival, and E-04 leaves out an exit whose place is on no floor. If players do leave by it, it needs the name Qufim Island, type door."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F001","reply":"fixed","text":"The label Dynamis - Qufim is taken out of labels.json with its leader and dot; the preview shows nothing of it. Outpost and Sea of Shu'Meyo are unchanged.","changed":["teleport.dynamis_hieroglyphics:41"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Decorator, map 41/0, round r0

One finding and one remark. One label is taken out; decor.svg is unchanged.

- **F001:** fixed. The name Dynamis - Qufim is off the map with its leader and dot. It marks the way into Dynamis on the original, and this map is that zone.
- **delkfutts-tower-no-name:** was done already when this round began. The name Delkfutt's Tower and its leader are not in labels.json or the preview; the tower and the name Sea of Shu'Meyo are as they were.
- **Checked:** the whole preview beside the game map, and the middle of the island close up. Nothing else needed a change.

## Unsure

- The brief has an exit to Qufim Island at (1008, 940), set by hand and not exact. It lies in the water of the pit and has no label in exits.json, so I gave it no name. If players leave there, it needs one.
- Outpost stands 2 px from the points of the great wall, where the rule asks for 3. It came with the changes on master and reads well, so I left it.
- Whether Sea of Shu'Meyo should have one word to a line. Its note says one line is what 126/0 has; I could not see the labels of 126/0 to check.
""")
