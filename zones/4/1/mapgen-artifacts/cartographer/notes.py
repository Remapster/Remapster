import json
p='out/handoff.json'
h=json.load(open(p,encoding='utf-8'))
e=[x for x in h if x['id']=='blind-tunnels'][0]
e['text']=("The north-west and south-west tunnels are covered ways (E-08) that lead nowhere: the data has floor to their ends but no exit or passage there. "
"A short solid wall line closes each end (wall-23 at 749 to 755, 715 to 720; wall-24 at 715 to 720, 1293 to 1299), as the remarks tunnel-end-f6 and tunnel-end-f10 ask (E-01). "
"Their sides stay dashed, and their mouths to the paths stay open. They get no label and no exit arrow. "
"All three tunnels are drawn about 8 px wide; in the data they are 4 to 7 px.")
h.append({"applies_to":{"box":[776,920,804,953]},"for":["reviewer"],"id":"shelf-f7",
"text":"The brief lists a piece of floor out of reach here (376 square yalms). The height map shows a rock shelf several yalms above the western path, on its north-east side. The drawing has it as part of the path's floor, with the wall behind it, as in the last reviewed drawing. No remark asks for a change, so it was left. By F-05 it could be bare paper, with the wall moved to the foot of the shelf; the path beside it would then be only about 5 px wide between the walls."})
json.dump(h,open(p,'w',encoding='utf-8'),indent=2,ensure_ascii=False)
p='out/report.md'
s=open(p,encoding='utf-8').read()
new='''# Bibiki Bay, map 4/1

## Regeneration, 2026-12-31, round r0
- tunnel-end-f6, done: a wall line (wall-23) closes the north-west tunnel where its floor ends, at 749,716 to 755,720.
- tunnel-end-f10, done: a wall line (wall-24) closes the south-west tunnel where its floor ends, at 720,1293 to 716,1299.
- Both lines are solid natural walls, slightly bowed like the end of the floor in the data. The two tunnel floors reach 1 to 2 px further, to the lines. The sides stay dashed and the mouths open.
- Nothing else in the drawing changed. The handoff entry blind-tunnels said that these ends are open; it is put right.
- `svgq.py finish`: the exit is reachable and the door is open. It lists 9 loose ends, all on lines that were there before, and 3 short drops without a line, the tallest 1.4 yalms. I left these.
- Unsure: the rock shelf at F-7 (776,920 to 804,953), which the brief calls out of reach, is drawn as floor of the western path. I left it as reviewed and named it in the handoff (shelf-f7) for the reviewer.
- Unsure: the low tunnel under the upper way at the south end (about 885,1335) also ends blind, with no line of its own across its end. The remarks do not name it, so I left it.

# Earlier run, 2026-12-27
'''
head='# Bibiki Bay, map 4/1\n'
assert s.startswith(head)
s=s[len(head):]
a="- Whether the north-west and south-west tunnels should be drawn to their ends. The game map shows only their first few px, and the data names no exit there.\n"
assert a in s
s=s.replace(a,a.rstrip('\n')+" (Settled on 2026-12-31: drawn to their ends and closed there.)\n")
open(p,'w',encoding='utf-8').write(new+s)
