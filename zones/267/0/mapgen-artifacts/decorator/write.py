import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='cave-drops-arrows':
        e['text']+=" The ledge lines wall-72 to wall-82 (W-05) run across the mouths under these arrows; each tail starts on the cave side of its line. The arrow at H-10 is moved 1 px east for that."
h.append({"id":"leafallia-by-hand","for":["reviewer"],"applies_to":{"box":[512,1444,748,1532]},
"text":"F003: the arrow of exit.leafallia does start about 10 px beside its road, but the label is marked by_hand, so an editor placed it and it stays as it is. An editor has to decide. Values that would do what F003 asks, worked out but not tried in a preview: anchor (731, 1450), label offset (-67, 56), arrow unchanged. The arrow then starts at about (725, 1452), its tip is at about (667, 1473), and the name stays where it is now."})
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F003","reply":"refused","text":"The finding is right about the place: the arrow starts about 10 px beside the end of its road. But exit.leafallia is marked by_hand: an editor placed it, my role guide says to leave it as it is, and mg puts back what I change there. An editor has to decide. Values for it, worked out but not tried in a preview: anchor (731, 1450), label offset (-67, 56), arrow angle, gap and length unchanged. The arrow then starts at about (725, 1452), and the name stays where it is, clear of the tip.","changed":[]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Kamihr Drifts, map 267/0, round r0 (regeneration for W-05)

## Remarks and findings

- **W-05, the reason for this run**: the cartographer's ledge lines run across all eleven cave mouths. I looked at each in the preview: the red arrow lies over the line, its tail in the cave and its head on the field. One arrow changed: at H-10 its tail barely reached past the new line, so it is moved 1 px east and 0.4 px south.
- **cave-drops-one-way** (Bev): still done. Eleven arrows at the smallest size, none at the other cave mouths.
- **F003**: refused, for an editor to decide. The arrow to Leafallia does start about 10 px beside the end of its road, but an editor placed this label by hand, so I left it. The handoff has values that would put it right; they are not tried in a preview.

The rest is as it was. No water and no stairs.

## Unsure

- Whether the editor still wants the Leafallia label where it is, now that its road is longer.
- The eleven drops are read from the data; I know of no try in the game.
- The arrows fill the narrow ways almost from side to side. Some heads come within half a px of a wall or just reach its line. Smaller than 0.3 is not allowed.
- The crystal at the tallest spire covers a part of wall-66 and the tip of wall-68.
- The arrow of Outer Ra'Kaznar starts 19 px beside the drawn floor. It was placed by hand too, so it stays.
""")
