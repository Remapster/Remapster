import json,pathlib
o=pathlib.Path(__file__).resolve().parent.parent/'out'
p=o/'review-delta.json'; d=json.loads(p.read_text())
d["summary"]="The twelve basins now have the round end, neck and wider outer end that the texture and the game map show, with the water fitted to them, and the inner rings of the eight platforms are gone. Nothing else moved and nothing broke: walls join, ways are open. Only F001 is left, a low one for compose."
d["new"]=[]
d["changes"]=[
{"id":"F001","status":"open","why":"The free ends of the platform sides, the ramp sides and the two shut side corridors are still cut off square in the finished map, as at (774, 698) and (627, 1461). It waits for compose; no role has anything to do."},
{"id":"F002","status":"fixed","why":"All twelve outlines have a round end at the hall, a neck and a wider outer end, and all are the same shape, turned or mirrored. At basin-1 the line follows the dark water between the banks in the texture and the heights. The chamber walls still meet the outlines on both sides. The other maps are not in this folder, so the match with 178/3 is for the zone review."},
{"id":"F003","status":"fixed","why":"Each of the twelve fills has the same points as the wall line round it, so water fills the new shape up to its line with no gap. The pond colour is unchanged."},
{"id":"F004","status":"fixed","why":"The eight inner rings are gone from the map; each platform is the ledge alone, with the ramp plain and open at its foot."}]
p.write_text(json.dumps(d,indent=1,ensure_ascii=False))
(o/'report.md').write_text("""# Review r0 after the zone review, 178/2, The Shrine of Ru'Avitau

All 64 cells asked for were looked at. F002, F003 and F004 are fixed. F001 (low, compose) stays open. No new finding.

## Unsure

- **Do the basins now look like those of 178/3, 178/5 and 178/15?** They fit this map's texture and game map. The other maps are not in this folder, so I could not lay them side by side.
- **The high ledge in the two entrance halls** is still left out. I agree with that: it lies 10 yalms up and reads as a cornice. F-03, read strictly, could ask for it in paler lines.
- **The basins' edge** is a wall line, not the thin water edge of S-04. It is also a rim and a drop of 3 to 4 yalms, so I left it.
- **How people reach the parts without a way on foot**: by the teleporter platforms, as the roles infer. Nobody has checked it in the game.

## Checked and fine

- reach, labels, leaders, decor-check: nothing new.
- lint, doors, drops: the same spots as in the last review, each looked at then.
""")
