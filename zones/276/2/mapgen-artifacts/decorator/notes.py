import json
p='out/handoff.json'; d=[e for e in json.load(open(p)) if e['id']!='shaft-outline']
for e in d:
    if e['id']=='no-names': e['text']="The game map prints no name but the title. The only two labels are places from the brief's table that have no zone line: Ra'Kaznar Turris at the corridor's end in I-8 (E-04) and the teleport to Cirdas Caverns at the small chamber in J-8 (N-02)."
    if e['id']=='cirdas-no-arrow': e['text']="Cirdas Caverns is reached by a teleport on the floor of the chamber, so its name is small and pale, type door (N-02), and has no arrow. It stands east of the chamber with a leader, so that it is not read as the name of the chamber in J-7 (F003)."
d.append({"id":"turris-no-arrow","for":["reviewer"],"applies_to":{"box":[950,1050,1270,1190]},"text":"By the remark central-shaft-label, Ra'Kaznar Turris has no arrow: its name stands below the shaft, and a straight leader joins it to a dot on the corridor's floor at (1205, 1064). It keeps the exit lettering, as the remark lets the name stay. No sign for the lift is drawn, also by the remark. The decor has no outline of the shaft any more: the cartographer's wall-9 is its one line."})
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Report, decorator, map 276/2, round r0

This run is for a regeneration ticket. There were no open findings and one remark.

- central-shaft-label: done.
  - `shaft.outline` is gone, so the square has one line, the cartographer's. `decor.svg` is now empty.
  - Ra'Kaznar Turris has no arrow. Its name is where it was, below the square. A straight, upright leader joins it to a dot at (1205, 1064) on the corridor's floor. The leader is 46 px from (1159, 1064) and clear of the brown, and it crosses only the corridor's south wall.
  - No sign for the lift is drawn. The handoff `shaft-outline` is gone; `turris-no-arrow` takes its place.
- Cirdas Caverns is now small and pale, type `door`. No remark asked for this: N-02 does since 2026-12-30, for a teleport to another zone. Its place and leader are as before.
- The ticket's reason, the solid sides of the way past an exit (E-02), needs nothing from the decorator. This map no longer has a way on past an exit.

Unsure:
- N-02 also makes the zone name at a lift small and pale, beside the word Elevator. Ra'Kaznar Turris keeps the exit lettering, because the remark says that the name stays and that no sign comes now. If the sign comes later, the lettering may have to change with it.
- From earlier runs: the dark red diamonds in the six small end chambers are plain floor here. The brief now lists a teleport to 276/1 in each. Teleports inside the zone get no name (N-02).
""")
