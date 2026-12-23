import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='lift-circle':
        e['text']="The circle is the shaft of lift @093. At this level only a balcony stands in it, along the south wall, reached from the south room; its north edge is the parapet. The rest is open shaft and has no floor on purpose, though the game's map fills the circle and the reach check names ways to 9/0, 9/5 and 9/7 inside it: those are the lift and floor of the other maps. A landmark or label for the lift would help."
    if e['id']=='tone-points':
        e['text']="The tone's main floor is set to -20, 4 yalm under the real one (-16), and the highest to 10. All floor on the lowest level keeps the plain colour, and only the staircase of the east hall gets a lighter tone."
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F003","reply":"fixed","text":"The shaft is open now. Floor is drawn only on the balcony along the south wall, from (984,1065) to (1064,1065), with its passage to the south room. A new line follows the parapet on its north edge, as the height map shows it. The circle's wall is unchanged. The reach check now names ways inside the shaft without floor, such as the lift at (1024,1024); that is meant. The surveyor's note lift-disc in the brief still asks for a full round floor; the 3D view agrees with this finding, not with the note.","changed":["floor-7","wall-t9813d"]}],open('out/replies.json','w'),indent=1)
n=open('out/notes.md').read()
if '# Round 3' not in n:
    n=n.replace("# Round 2","# Round 3\n\n- F003, fixed: the lift shaft has floor only on the balcony along its south wall, with a line along the parapet. The rest is open shaft. This replaces the full round floor of round 1, which followed the surveyor's note `lift-disc`.\n\n# Round 2",1)
    n=n.replace("- The lift shaft as a full circle, open to the south room.","- The lift shaft as a full circle, open to the south room (floor changed in round 3).")
    n=n.replace("- `wall-tc7874` and `wall-t9813d`: edges of the partial floor data in the lift shaft, no walls.","- `wall-tc7874`: mostly the edge of partial floor data in the lift shaft. Its west part is the parapet, drawn since round 3 as part of `wall-t9813d`.")
    open('out/notes.md','w').write(n)
