import json,pathlib
r=pathlib.Path(__file__).resolve().parent.parent
p=r/'out/review-delta.json'; d=json.loads(p.read_text())
d['summary']="The map is clean and close to the game map: halls, corridors, warp platforms and stairs are at their true places, every wall joins, and nothing closes a way. One fault is left: the four side channels are drawn as plain wedges, where the game map and the data have a narrow middle between two wider ends."
d['new']=[{
 "role":"cartographer","cell":"F-7/d4","box":[790,916,857,985],
 "ids":["ledge-tb6adb","ledge-7","ledge-tea994","ledge-tccf19"],
 "severity":"medium","category":"correctness",
 "title":"The four side channels lack their narrow middle",
 "text":"The closed line of each side channel runs straight from the hall to the wide far end, so the channel reads as a wedge. The game map draws a narrow middle between two wider ends (M-01, M-03), and the height map and texture agree: on both sides of the middle stand blocks up to about 5 yalms over the bed, and the line now runs outside them, so water lies over the blocks. Right looks like this: bring both long sides in along the inner edge of the blocks, in a few plain points, and leave the rim in the hall and the far end as they are. For ledge-tb6adb, read from the height map: the north-east side about (816,925), (823,931), (823,942), (832,951), (853,953); the south-west side about (825,981), (823,962), (814,952), (802,951), (797,944). That leaves a middle about 13 px wide. The other three are mirrors of it: ledge-7 at (2048-x, 1792-y), ledge-tea994 at (x, 2048-y), ledge-tccf19 at (2048-x, y+256). The decorator's water then follows the new lines. Also in: G-7, F-8, G-8, I-6, J-6, I-7, J-7, F-9, G-9, I-9, J-9, I-10, J-10."}]
p.write_text(json.dumps(d,indent=1,ensure_ascii=False)+"\n")
(r/'out/report.md').write_text("""# Review r0, map 178/3 (The Shrine of Ru'Avitau)

All 41 cells looked at. One finding, medium, for the cartographer: the four side channels lack the narrow middle that the game map and the data show. The decorator's handoff `channel-waist` says the same, and I agree with it.

## Unsure

- **Water in the side channels.** The brief's table says the game map shows no water there. The data marks it as water and the game map fills it with a grey that no hall has, so I left it as water. An editor who knows the place may see it otherwise.
- **Width of the gates.** The eight gates are 22 px wide, and the corridor is drawn 30 px wide with no narrower spot at them. R-06 (Dungeon) asks for the true width of a doorway; W-07 lets a jog under 1.5 yalms go, and this one is about 1.2 yalms a side. I followed W-07 and the cartographer's handoff `smooth-walls`, and raised nothing.

## What the checks flag, and why it is fine

- `lint`, 8 loose ends: the feet of the four warp stairs, open on purpose.
- `doors`, 16 with no line: eight are the gates, open across the corridor; eight are standing stones, no openings.
- `reach`, 2 places: the north and south halves do not join on the game map either.
""")
