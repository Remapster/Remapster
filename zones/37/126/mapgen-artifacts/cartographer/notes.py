import json
p='out/handoff.json'
d=json.load(open(p))
d=[e for e in d if e['id']!='gates-shut']
d.insert(1,{"id":"gates-shut","for":["reviewer","decorator"],"applies_to":{"box":[740,950,1308,1018]},
"text":"The west and east gates of the central hall (F-8 and J-8) are shut on purpose, each with one wall line (wall-56, wall-57), as the remark shut-gates asks. Fixed door leaves fill both openings; the floor data runs on under them. The hall is reached by its two south doors, at (896,1112) and (1152,1112), which stay open. The short ways on the outer side of each gate are floor people get to, at full strength: no pale walls and no red arrow there."})
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/report.md'
s=open(p).read()
a=s.index('**This round.**'); b=s.index('**Drawn.**')
s=s[:a].replace('round r1','regeneration, round r0')+'''**This round.** Remark shut-gates is done. The west gate of the central hall (F-8) and its east gate (J-8) each have a built wall line straight across: wall-56 from (770,974) to (770,994), wall-57 from (1278,974) to (1278,994). In the 3D view, door leaves fill both openings, seen from either side, and one sees through both south doors. The floor on both sides is as it was. In the drawing every hall and corridor is still joined to the rest, the central hall by its two south doors. Nothing else changed, and there were no open findings.

**Earlier rounds.** The first drawing had no remarks, findings or game map to go by. The round after it fixed F001 in both six-sided chambers: the slopes round the shaft became floor, and the pit's line follows the brink. The four far slopes of each have pale walls, because the lamp arms and pillars close the way to them.

'''+s[b:]
open(p,'w').write(s)
