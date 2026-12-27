import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map follows the data and the game map closely: all tunnels, halls, the six passages and the exit are there, open and joined, and the ledges and stair lines are in place. Open for the editors: whether people can walk through the rock at two spots of the west tunnel, and why the climbs to 193/1 have no height tone. Nothing is asked of the three roles."
d['new']=[
{"role":"data","cell":"F-11/d4","box":[724,1428,808,1518],"ids":["wall-tbcb15.1","wall-t5f5cb.1","floor-10"],"severity":"medium","category":"correctness",
"title":"Rock stands across the west tunnel at two spots where the map shows it open",
"text":"The covered way west of the west hall is drawn open to the hall near (802, 1440) and to the passage to 193/14 near (728, 1504). In 3D a closed rock wall stands across both, seen from either side: from (818, 1440) and (788, 1440), and from (740, 1504) and (712, 1504). At the same spot in the east hall, near (1118, 1440), the way is visibly open. The walkable floor runs through both rocks without a break, so they may be rock that people can walk through, but the files here do not prove it. Please check in the game or in its collision data. If people can pass, the drawing is right as it is (E-08). If they cannot, each closed spot needs a line across it. Also in: F-12."},
{"role":"compose","cell":"H-4/a4","box":[916,512,1004,640],"ids":["terrain.gen.tone"],"severity":"low","category":"design",
"title":"The climbs to 193/1 have no height tone",
"text":"The floor has the same colour, #eac883, at about -8.5 yalm by the passage at (928, 512) as in the halls at about -32. mg tone gives the main floor as -32.01 and one step as 15 yalm, so the floor above about -17 lies a full step higher, but the group terrain.gen.tone in map.svg is empty. By H-01 and H-02 these long ramps should get lighter towards their upper ends. If the tone is left out on purpose in narrow tunnels, this can be accepted. Also in: G-4, H-5, H-6, G-6, I-6."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 193/15, Ordelle's Caves

All 39 cells were looked at. Two findings, both for the editors; none for a role.

## Unsure

- **West tunnel (F-11, F-12), medium, for data.** Rock stands across its mouth at the west hall and across the passage to 193/14, seen in 3D from both sides. The walkable floor runs through both. I could not prove whether people can walk through, so somebody should check in the game. The second rock is in no handoff: the surveyor's calls that passage open.
- **Height tone (G-4 to I-6), low, for compose.** The tunnels climb about 24 yalm to 193/1 with no change of tone, and the tone group in map.svg is empty. This may be meant for narrow tunnels; I found no rule that says so.

## Looked at and left

- The drops check lists 115 spots with no line, up to 2.2 yalm. The tallest, near (727, 1502), and the one near (802, 1438) are the feet of the two rocks above. I did not look at each of the others one by one; in the pictures I saw no other drop across a way without a line.
- I-14 is empty because the game map has only its title banner there.
- The small chamber beside the middle hall lies apart from the way next to it in the data, so the crossing lines of the game map are rightly not drawn.
""")
