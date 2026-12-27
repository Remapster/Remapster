import json,pathlib
r=pathlib.Path(__file__).resolve().parent.parent
p=r/'out/review-delta.json'; d=json.loads(p.read_text())
d['summary']="The map is clean and close to the game map. The four side channels now have their narrow middle between two wider ends, the water follows the new lines, and nothing else changed. No finding is left open."
d['new']=[]
d['changes']=[{"id":"F001","status":"fixed","why":"All four closed lines now follow the inner edge of the blocks, with a middle about 13 px wide, as on the game map and the height map; the water stops at the line, and the hall walls still meet it."}]
p.write_text(json.dumps(d,indent=1,ensure_ascii=False)+"\n")
(r/'out/report.md').write_text("""# Review r1, map 178/3 (The Shrine of Ru'Avitau)

All 37 cells looked at. F001 is fixed at all four side channels. No new finding, none open.

## Unsure

- **Water in the side channels.** The brief's table says the game map shows no water there. The data marks it as water and the game map fills it with a grey that no hall has, so I left it as water. An editor who knows the place may see it otherwise.
- **Width of the gates.** The eight gates are 22 px wide, and the corridor is drawn 30 px wide with no narrower spot at them. R-06 (Dungeon) asks for the true width of a doorway; W-07 lets a jog under 1.5 yalms go, and this one is about 1.2 yalms a side. I followed W-07 and the cartographer's handoff `smooth-walls`, and raised nothing.

## What the checks flag, and why it is fine

- `lint`, 8 loose ends: the feet of the four warp stairs, open on purpose.
- `doors`, 16 with no line: eight are the gates, open across the corridor; eight are standing stones, no openings.
- `reach`, 2 places: the north and south halves do not join on the game map either.
""")
