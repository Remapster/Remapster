import json,pathlib
o=pathlib.Path(__file__).resolve().parent.parent/'out'
p=o/'review-delta.json'; d=json.loads(p.read_text())
d["summary"]="Stair lines now show the steps up to all eight platforms and on both ways up from the north passages, in the right places and faint enough to read as stairs. Nothing else changed. Only F001 is left, a low one for compose."
d["new"]=[]
d["changes"]=[
{"id":"F001","status":"open","why":"The free ends of the platform sides, the ramp sides and the two shut side corridors are still cut off square, as at (568, 742) and (627, 1461). It waits for compose; no role has anything to do."},
{"id":"F005","status":"fixed","why":"Each of the eight flights has four faint stair lines, 4 px apart, from side to side of the ledge, and the foot is open. At platform 1 they lie on the steps that the texture, the heights and a close 3D view show between y 744 and 757. The likeness to 178/4 is for the zone review, as that map is not in this folder."},
{"id":"F006","status":"fixed","why":"21 faint stair lines cross each way from y 452 round the bend to x 382, and x 1666 in the east. The heights climb in steps from 8 to 16 yalms over just that stretch and are flat after it, and 3D views on both sides show the treads. The lines turn with the bend, stay apart at the inner corner and end at the walls."}]
p.write_text(json.dumps(d,indent=1,ensure_ascii=False))
(o/'report.md').write_text("""# Review r0 after the second zone review, 178/2, The Shrine of Ru'Avitau

All 60 cells asked for were looked at. F005 and F006 are fixed. F001 (low, compose) stays open. No new finding.

I missed both flights of steps in my first review: I took the platforms' way up for a ramp and did not notice the steps at the north passages. Low, close 3D views show them plainly.

## Unsure

- **Do the stair lines match those of 178/1, 178/3 and 178/4?** Those maps are not in this folder.
- **The short faded piece past each north passage** has no stair lines, though the steps go on down into 178/1. No rule asks for them there, so I left it.
- **The high ledge in the two entrance halls** is still left out. I agree with that: it lies 10 yalms up and reads as a cornice. F-03, read strictly, could ask for it in paler lines.
- **How people reach the parts without a way on foot**: by the teleporter platforms, as the roles infer. Nobody has checked it in the game.

## Checked and fine

- hall-ramps-plain: the slope in the entrance halls is smooth in the 3D view, and its heights climb evenly, so it rightly has no stair lines.
- reach, labels, decor-check: nothing new.
- lint, doors, drops: the same spots as in the earlier reviews.
""")
