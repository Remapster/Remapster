import json,re
p='out/decor.svg'; s=open(p).read(); assert 'pillar-27' not in s
C=[(627,y) for y in(880,889,899,909,928,937,947,957)]+[(646,918),(665,950)]
new=''.join(f'<rect id="pillar-{i}" data-layer="decorations" class="rm-f-ink_deco" x="{x-3}" y="{y-3}" width="6" height="6"/>\n' for i,(x,y) in enumerate(C,27))
s=re.sub(r'(<rect id="pillar-26"[^>]*/>\n)',lambda m:m[1]+new,s); open(p,'w').write(s)
L=json.load(open('out/labels.json'))
L['labels'].append({"id":"teleport-hall-of-transferrence","type":"door","anchor":{"map":[832,704]},"label":{"text":"Hall of Transferrence","align":"right","valign":"middle","offset":[-31,20]},"note":"brief: the table of exits, Hall of Transferrence (14); the teleport stands on the round platform at (832, 704). The game map prints no name. On the bare paper west of the arm, as the arm is too narrow for it"})
json.dump(L,open('out/labels.json','w'),indent=2)
H=json.load(open('out/handoff.json'))
for e in H:
    if e['id']=='ruin-pillars': e['text']+=' The row at x 627 has eight, not six: those at y 937 and 947 stand on lighter ground in the texture, but the 3D view shows their feet on the floor.'
H.append({"id":"name-hall-of-transferrence","for":["reviewer"],"applies_to":{"box":[585,690,846,742]},"text":"The name belongs to the round platform at 832,704, a teleport to zone 14. It has no arrow and no leader: its end is about 30 px from the platform's middle, with only the island's outline between."})
json.dump(H,open('out/handoff.json','w'),indent=2)
json.dump([
{"id":"F005","reply":"fixed","text":"The name Hall of Transferrence stands on the bare paper just west of the arm, type door, without an arrow. Its end is about 30 px from the middle of the platform, so it has no leader (N-10). It is clear of both islands and lies between two grid lines.","changed":["teleport-hall-of-transferrence"]},
{"id":"F006","reply":"fixed","text":"The six pillars are drawn, the last at y 957, where the texture has it. The row has two more, at y 937 and 947: they stand on lighter ground in the texture, and the 3D view from 642,942 shows their feet on the floor and the beam on top. So it is eight. Two single pillars that were missing in the same way are drawn too, at 646,918 and 665,950. The one at 685,931 is left out, as the end of wall-14 covers it.","changed":[f"pillar-{i}" for i in range(27,37)]}],open('out/replies.json','w'),indent=2)
r=open('out/report.md').read()
r=r.replace('# Decorator, map 20/0 Promyvion - Mea, round r0\n','''# Decorator, map 20/0 Promyvion - Mea, round r1

## Round r1
- **F005**: done. The teleport to the Hall of Transferrence (G-6) has its name, small and pale, on the bare paper west of the arm, with no arrow and no leader.
- **F006**: done. The row of pillars east of wall-8 is drawn. It has eight pillars, not six: the 3D view shows two more, at y 937 and 947. Two single pillars at (646, 918) and (665, 950) were missing too and are drawn.
- Unsure: the foot of the pillar at (665, 950) is half faded in the 3D view, so it is the least certain of the ten.

## Round r0
''').replace('so no name or landmark is missing.','so no name or landmark of it is missing.')
open('out/report.md','w').write(r)
