import json,pathlib
r=pathlib.Path(__file__).resolve().parent.parent
p=r/'out/review-delta.json'; d=json.loads(p.read_text())
d['summary']="The map is clean and close to the game map. The four side channels now have the pond colour, and their shapes are unchanged. The stair lines on the warp platforms stay, because the way up has real steps. No finding is left open."
d['new']=[]
d['changes']=[
{"id":"F002","status":"fixed","why":"All four channels have the class rm-f-pond, in decor.svg and in the finished map; no rm-f-water shape is left, and shapes and outlines are as before."},
{"id":"F003","status":"withdrawn","why":"The finding rests on an even slope without steps, and that is not so. The 3D views at the north-west and south-west platforms show a flight with clear treads and risers between the two side walls, so F-08 asks for the stair lines. The texture hides the steps because they have the colour of the hall. The point of Z-01, one drawing for one model, stays for the zone: the drawing that fits the data is this one, a ring, two side walls and thin stair lines, open at the foot."}]
p.write_text(json.dumps(d,indent=1,ensure_ascii=False)+"\n")
(r/'out/report.md').write_text("""# Review r0 after the zone review, map 178/3 (The Shrine of Ru'Avitau)

All 5 cells looked at. F002 is fixed, F003 is withdrawn. No new finding, none open.

## For the zone review and the editors

- **Warp platforms (F003).** The way up is a flight of steps, not a ramp. The 3D views at two of the four platforms show treads and risers. The height map alone does not prove it: with steps about 1 px deep, a smooth slope would read much the same there. So the stair lines stay here. If the other maps of the zone have the same model, they need the stair lines too for Z-01. I see only this map, so I could not check them.

## Unsure

- **Water in the side channels.** The brief's table says the game map shows no water there. The data marks it as water and the game map fills it with a grey that no hall has, so it stays water, now in the pond colour.
- **Width of the gates.** The eight gates are 22 px wide, and the corridor is drawn 30 px wide with no narrower spot at them. R-06 (Dungeon) asks for the true width of a doorway; W-07 lets a jog under 1.5 yalms go, and this one is about 1.2 yalms a side. I followed W-07 and raised nothing.

## What the checks flag, and why it is fine

- `lint`, 8 loose ends: the feet of the four warp stairs, open on purpose.
- `doors`, 16 with no line: eight are the gates, open across the corridor; eight are standing stones, no openings.
- `reach`, 2 places: the north and south halves do not join on the game map either.
""")
