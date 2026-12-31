import json
p='out/handoff.json'
h=[e for e in json.load(open(p)) if e['id'] not in('tower-leader','tower-keeps-name')]
for e in h:
    if e['id']=='names-from-original':
        e['text']="The game map of 41/0 prints no place names, only its title. Sea of Shu'Meyo and Outpost come from the original 126/0 and are kept, since an event has the names of the place it copies (battlefield page). The spelling Shu'Meyo is that of the remark delkfutts-tower-no-name."
        e['applies_to']={'box':[834,357,1911,786]}
    if e['id']=='sea-name-one-line':
        e['text']="Sea of Shu'Meyo has the type sea and stands on one line, not one word to a line: its note says type, line breaks and place are those of the new 126/0, and this run keeps what the original changed. There is no water-names.json here and the original's labels are not in this sandbox, so I could not check that. If 126/0 has one word to a line, this label should too."
h.append({"id":"tower-without-name","for":["reviewer"],"applies_to":{"box":[572,480,776,812]},"text":"Delkfutt's Tower has no name here on purpose (remark delkfutts-tower-no-name, N-15): people enter it on the original but not here. Its shape stays as drawn. The label and its leader were gone from labels.json already when this run began."})
h.append({"id":"outpost-close-to-buttresses","for":["reviewer"],"applies_to":{"box":[834,746,942,790]},"text":"svgq labels reports Outpost 2 px from great-wall-south and 2.6 px from great-wall-north, under the 3 px of N-07. It took the smaller type region already, the field between the buttresses and the plateau's wall leaves no more room, and it reads clearly in the preview. It came in with the changes on master, so it stays."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Decorator, map 41/0, round r0

One remark, no findings. The rest of the work was to check the changes taken over from master and from the original.

- **delkfutts-tower-no-name:** done. The name Delkfutt's Tower and its leader are off the map. They were gone from labels.json already when this round began; I checked that nothing of them is left in the preview. The tower is unchanged, and so is the name Sea of Shu'Meyo. The handoffs tower-keeps-name and tower-leader are taken out, as the remark asks.
- **Not carried over from the original:** the lines on the tower's shoulders and foot are on this map already. The other entries of mine there are the two labels, tower and sea, which stay as above.
- **Closed ways (E-11):** no stairs, exit labels or arrows are left behind the three closings, and the sea closes round the end of the south-east cave.
- decor.svg and labels.json are unchanged in this round.

## Unsure

- Outpost stands 2 px from the points of the great wall, where the rule asks for 3. It came with the changes on master and reads well, so I left it.
- Whether Sea of Shu'Meyo should have one word to a line. Its note says one line is what 126/0 has; I could not see the labels of 126/0 to check.
""")
