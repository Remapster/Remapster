import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({
"J-9":"Tunnel loop is open all round; wall-58 marks a step of about 3 yalm that runs out as a ramp beside it; the tip of the red arrow keeps clear of wall-25.",
"K-8":"The way north past the passage is solid and fades out evenly; clean.",
"K-9":"The red arrow starts on the high floor, crosses wall-57 square and its head lies in the chamber; the way at 1408,1118 fades out; clean."})
d['summary']="The map is sound: all ways, doors and passages are open, the four house fronts have one even line, and both red arrows stand as the remarks ask. The solid sides of the four ways past the passages came through from master. One blemish is new: a small break in the tunnel wall at 735,804."
d['remarks']={k:'followed' for k in ["cartographer:hut-fronts-once","decorator:arrow-starts-above","decorator:arrow-to-map-1"]}
d['new']=[{"role":"compose","cell":"F-6/b4","box":[730,799,742,809],"ids":["floor-5","wall-t5cb6d.1"],"severity":"low","category":"design","title":"The tunnel wall breaks where the way past the passage begins",
"text":"On the finished map the south wall of the way east has a small break at about 735,804: the side that compose adds along floor-5 ends with a round end, and wall-t5cb6d.1 starts again about 1 px further east and 1 to 2 px lower. It shows as a nick even at zoom 1. In drawing.svg the two meet exactly: floor-5 has its corner at 736,805 and wall-t5cb6d.1 starts there, so the cartographer has nothing to mend. Right: one line without a break (W-04, E-02), as at the other passages, 704,832, 1344,1088 and 1408,1152, where the sides run through."}]
d['changes']=[{"id":"F012","status":"fixed","why":"wall-36, wall-37, wall-53 and wall-54 are gone. At zoom 10 each of the four fronts is one even line, the court walls reach the houses on both sides, and no floor shows inside."},
{"id":"F001","status":"fixed","why":"The arrow is at 0.55 of its size: its tail lies on the high floor, its head in the chamber, clear of the walls. Only the ledge wall-57 fades where the arrow crosses it, as E-09 has it."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of map 65/3 (Mamook), for the regeneration ticket

The three new remarks are followed, F012 is fixed, and the solid sides of the four ways past the passages (floor-4 to floor-7) came through from master. They replace the dashed sides that F005 once asked for. One new finding, low and for compose: a small break in the tunnel wall at 735,804 (F-6).

## Routes

- From the passages at 704,832 and 736,800 through the tunnels to the west court (F-6, E-7, F-7): readable. Raised the break at 735,804. The short line at 776,857 is a real step of about 3 yalm with a ramp beside it.
- From the west court through door _1t2 to the west cave and its side chambers (F-8, E-8, E-7): open all the way, nothing raised.
- From the west court east through the tunnel to the east court (G-7, G-8, H-8, H-7, I-7): open, nothing raised.
- From the east court to the side chamber at 1024,1056 (I-8, H-8): open, nothing raised.
- From the east court through door _1t6 to the chamber under the bank (J-8, J-9, K-9): open. The arrow shows that people only come down from the passage at 1344,1090; the heights show about 3 yalm there.
- From the east court south and east to the passage at 1408,1152 (I-9, J-9, K-9): open. The short line at 1271,1187 is a real step of about 3 yalm with a ramp beside it.
- The game map beside the whole map: the same courts and tunnels. It has no landmark that ours lacks.

## What I am unsure of

- **Both red arrows.** That people cannot get back up at the bank (K-9) and at the end of the north-west tunnels (E-6) is measured, not tried in the game. The second drop lies on 65/1, which my sandbox does not have.
- **The ground south-east of the west stream (F-8).** The drawing closes it off with the stream, the bank wall-31 and the terrace. People may well wade across. Somebody should try it in the game.
- **Whether the streams should be water at all.** The game map shows none. I follow the earlier zone review.
""")
