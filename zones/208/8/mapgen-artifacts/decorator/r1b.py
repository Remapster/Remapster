import json
p='out/decor.svg'; t=open(p).read()
a='x="856" y="905" width="112" height="40" transform="rotate(-90 900 926)"'
assert a in t
t=t.replace(a,'x="858" y="909" width="112" height="40" transform="rotate(-90 902 930)"'); open(p,'w').write(t)
racks=[f'egg-rack-{i}' for i in range(1,5)]
json.dump([{"id":"F003","reply":"fixed","text":"The four racks are drawn as thin lines with four small circles each, two upright and two level, at the places of the texture. Map 1 is not in this folder, so the look follows your description: please compare the size of the circles (2 px radius) and the line (rm-s-decoration) with egg-rack-1 there.","changed":racks}],open('out/replies.json','w'),indent=2)
h=json.load(open('out/handoff.json'))
h[0]['id']='little-decor-meant'
h[0]['text']="The decor is only the four egg racks of the H-7 chamber and the red arrow into the pit. The game map draws no water, landmark or name here. The small boulders, sacks and jars in the texture are furnishings it leaves out. The rows of lines at the west walls of the G-9 and H-9 chambers are sacks, not stairs."
h.append({"id":"pit-arrow","for":["reviewer"],"applies_to":{"box":[880,860,925,972]},"text":"The red arrow pit-drop stands on the rim ledge-tcf4b7 at the neck (E-09): the rim is a ledge people drop over and cannot walk back up. It is for that ledge, not for the trap floor in the middle, which has no sign (R-07). It crosses the dashed line of the cave way below, as the bowl leaves no place clear of it. If map 6 has no arrow at the same kind of rim, one of the two should change (Z-01)."})
json.dump(h,open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write("""# Decorator, 208/8 Quicksand Caves, r1

- **F003, fixed:** the four egg racks of the H-7 chamber are drawn, thin lines with four small circles each.
- **New, for the cartographer's pit rim:** a red one-way arrow at the neck of the G-7 chamber, pointing north into the bowl (E-09). People drop in and cannot walk back up.
- **Unchanged:** the exit label. It keeps clear of every line. No water, landmarks or stairs, as the game map and the data show none.

## Unsure

- The look of the racks follows the finding's words. Map 1 is not in this folder to compare with.
- The arrow crosses the dashed line of the cave way below. The style guide gives arrows to ledges but none to pits; the rim is drawn as a ledge, so it has one. Map 6 should do the same at its pit.
- Nothing but the dashed line tells players that the trap floor drops them into the cave way. A label needs an editor's remark.
""")
