import json
p='out/handoff.json'; h=json.load(open(p))
out=[]
for e in h:
    if e['id']=='west-way': continue
    if e['id']=='west-square':
        e={"id":"west-shaft","for":["reviewer","decorator"],"applies_to":{"box":[972,814,1144,964]},
           "text":"Drawn as the remark west-shaft-pit asks: an open shaft nobody can walk on, one closed line (wall-66) with the pit mark, x 974 to 1118, y 817 to 961, no floor inside; compose fills it brown (W-12). The corridor from the east now ends at the shaft's east edge, x 1118, with plain floor and full walls, and the shaft's line runs across its end as the sill. That line is meant, though the brief lists the exit to Outer Ra'Kaznar at (1118, 888): people leave there by the lift, not on foot. The fading way on past the exit is gone. The data's floor ends at x 1140; the last 22 px are drawn because the remark asks for them. Nothing else is drawn at the corridor's end round (1120, 888): the remark says a sign for the lift comes there later. This replaces the entries west-square and west-way."}
    if e['id']=='east-hall':
        e['text']+=" The outline round all three (wall-65) has paler lines, as the remark east-hall-unreached asks: nobody can reach them. The floor keeps its usual colour."
    if e['id']=='passages-in-table':
        a="so the walls are closed there, except at the west way (1140, 888)."
        assert a in e['text']
        e['text']=e['text'].replace(a,"so the walls are closed there. At (1140, 888) the corridor runs on to the shaft (see west-shaft); that is no passage to 276/0 either.")
    out.append(e)
json.dump(out,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Report, map 276/1, round r0

Two remarks were new in this run, and both are drawn. The rest of the drawing is unchanged.

- **west-shaft-pit**: the square at H-7 is one closed wall line with the pit mark (wall-66), x 974 to 1118, y 817 to 961, with no floor inside. It shows brown in the preview. The way on past the exit (floor-90) is gone. The corridor's floor and its two walls now run to x 1118, where the shaft's line closes the end.
- **east-hall-unreached**: the outline round the platform, the corridor and the square hall (wall-65) has the mark for ground nobody can reach, and its lines are paler in the preview. Its shape and the floor are as they were.
- **east-hall-draw** and **bridge-piece-i11**: drawn in an earlier run and still so. Only the lines of the east hall became paler.

In the handoff, one entry on the shaft replaces west-square and west-way, and the entries on the east hall and the passages are brought up to date.

Checked: the preview of the whole map beside the game map, and the two changed places close up. Compared with the preview from before, nothing visible changed outside those two places.

Done on purpose, as before:
- The floor of the east hall is on the drawing layer floor-L1, though it is no upper level. On floor-L0 compose laid a false dark triangle over it.
- The broken bridge pieces at (1124, 1064) and (1236, 1432) are left out: the game map does not show them.

What `svgq.py finish` still lists:
- 4 doors as "wall through": the door boxes are wider than the corridors, and the ways are open.
- 2 ways to 276/0 without floor, at (595, 782) and (1427, 654): they lie far below this map, as do the others in that table.
- 134 drops beside walked floor with no line; the last report named 5. No line was added. I looked at two places close up, a pair of platforms at L-4 and L-5 and the hall at D-2. The drops there are a small post in the middle of a platform (6.6 yalms) and shallow recesses in the corners of the hall (1.3 yalms), and the game map draws neither. The others were judged from the list only, by their like heights and lengths. Why the number rose was not looked into.

Unsure:
- The recesses in the hall corners are a little over the 1 yalm from which a drop has a line (W-05). They are left without one, as on the game map.
- The corridor's last 22 px, x 1118 to 1140, have no floor in the data. They are drawn because the remark asks for them.
- The east hall has no floor in the data. Its tone says nothing about its height.
""")
