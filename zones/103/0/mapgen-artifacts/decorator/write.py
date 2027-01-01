import json
p='out/handoff.json'; h=[x for x in json.load(open(p)) if x['id'] not in('maw-name','dynamis-name')]
h+=[{"id":"maw-name","for":["reviewer"],"applies_to":{"box":[1070,1020,1196,1130]},
"text":"Abyssea - Misareaux now stands on the sand north of Siren Sands, as the remark ticket-2026-12-31 asks. Its leader crosses no wall. `leaders` says that it crosses the label of Siren Sands: that is only the empty right edge of the text box, the letters end about 5 px beside it. `labels` names palm-selbina-1: that is the empty corner of the palm's box, no frond or trunk touches the letters. The dot is on the sand, about 8 px west of the place in the data, which lies beside the cliff line."},
{"id":"dynamis-name","for":["reviewer"],"applies_to":{"box":[805,773,945,935]},
"text":"Dynamis - Valkurm is there by the remark dynamis-name. The place it gives, 944,908, lies inside the cliff, about 6 px behind the wall line, so the dot stands on the sand in front of it, at 937,930. There is no room for the name within 40 px of it, so it has a leader, which crosses the cliff line once."}]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
a=s.index('## Remarks'); b=s.index('## Unsure')
s=s[:a]+"""## Remarks
- ticket-2026-12-31 (N-11): it holds, and is carried out. The old leader started about 3 px from the cliff line, ran along it and crossed the cliff and the covered way. Abyssea - Misareaux now stands in two lines on the sand north of Siren Sands, with a short upright leader that crosses no wall. Its dot is on the sand, clear of the cliff.
- dynamis-name: carried out. "Dynamis - Valkurm" stands in two lines, type door, on the bare land northwest of the way in, left of the Outpost leader. A slanted leader crosses the cliff line once and ends on the sand in front of the way in.
- selbina-label: carried out in an earlier run and left as it is. There is no arrow into Selbina, and the name stands in the middle of the land.

All decor and all other labels are as in the last run. I looked at the whole map in the preview, and at both changed places close up.

"""+s[b:].replace("## Unsure\n","""## Unsure
- Abyssea - Misareaux and Siren Sands stand close above each other, both in slanted letters. The leader passes between the n of Siren and the cliff, with about 5 px to each side. Every place on the land to the east needs a leader that crosses at least the cliff, and passes the covered way or Lufaise Meadows.
- The place given for Dynamis lies about 6 px inside the cliff. The data calls it "set by hand, not exact", and neither the texture nor the 3D view showed me the way in itself. The dot is about 23 px south of it, on the sand.
""",1)
open(p,'w').write(s)
