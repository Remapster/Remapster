import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="Both teleporter chambers now show the two piers that shut the walkway, and the west shaft reads as a hole over the storey below. No fault is left for a role; only the square ledge ends remain, for compose."
d['coverage'].update({
"I-11":"railings and shaft edge right; the pit fill stays, as only a closed shaft bottom lies below",
"J-11":"unchanged, chamber's slanted wall right",
"I-12":"the lower left pier of the east chamber is drawn, lines join",
"J-12":"the lower right pier is drawn, lines join; the strip south of the piers is closed"})
d['changes']=[
{"id":"F001","status":"fixed","why":"All four piers are drawn from the outer wall to the shaft's edge with no floor in them, and the lines join. The strip south of them is closed off with full lines, as the floor data counts it as reached; handoff south-strips asks the editor whether it should be paler."},
{"id":"F002","status":"fixed","why":"I checked both in 3D. Under the west shaft lies the ring chamber and corridor of the storey below, so a hole is right (W-11). Under the east one is only the dark, closed bottom of the shaft, so a pit is right (W-12). What happens to people who fall in the west is asked of the editor in shaft-west-hole."},
{"id":"F003","status":"open","why":"Unchanged: ledge-1, ledge-taff22 and the railings still end square on the finished map. It is for compose or the editors, not for a role."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
r=r.replace("# Review r0","# Review r1",1)
r=r.replace("The picture promises a full way round; two piers shut it. Raised.","Walked again in r1: the two piers now shut the way on both sides, and the strip south of them is closed. A player sees that there is no way round.")
i=r.index("## Unsure")
r=r[:i]+"""## Unsure

- Whether people who fall into the west shaft walk on in the storey below or are carried away. If carried away, it is a pit like the east one.
- Whether anybody reaches the strips south of the piers. The data says so, but in the west chamber its only link is a sliver of about 2 px. If nobody does, their lines should be paler (F-03).
- Whether the door between the wings ever opens in the game.
- Whether compose leaves the ledge ends square on purpose, as ends at an opening (F003).
"""
open('out/report.md','w').write(r)
