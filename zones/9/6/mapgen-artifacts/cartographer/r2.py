import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='east-stairs-drawn' and 'one tone lighter' not in e['text']:
        e['text']+=" The landing and upper flight are one tone lighter than the hall."
h=[e for e in h if e['id']!='tone-points']
h.append({"id":"tone-points","for":["decorator","reviewer"],"text":"The tone's main floor is set to -20, 4 yalm under the real one (-16), and the highest to 10. All floor on the lowest level keeps the plain colour, and only the staircase of the east hall gets a lighter tone. At -21 and lower a false light patch shows in the lift shaft, where the data has no floor.","applies_to":{"box":[836,836,1424,1212]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F001","reply":"partly","text":"The landing and upper flight are now one tone lighter than the hall floor (#f3e0b2 against #f1daa4), so the raised piece ends visibly at its top (x 1132) and at the foot of the landing. Set with mg tone: main floor -20, highest 10. A nearer highest point alone did nothing: mg keeps it at least 30 yalm above the main floor, one step is then 7.5 yalm, and the staircase, toned as one piece, stays under it. So the main point sits 4 yalm under the real floor; the hall and all other floor keep the plain colour. One step is the most I got: main points down to -24 and a separate piece for the upper flight gave the staircase no second step, and from -21 a false light patch shows in the lift shaft. The step is soft, so please judge if it is enough. Staircase, edges and door opening are unchanged.","changed":["floor-6"]}],open('out/replies.json','w'),indent=1)
n=open('out/notes.md').read()
if '# Round 2' not in n:
    n=n.replace("# Pso'Xja 9/6, round 1","# Pso'Xja 9/6\n\n# Round 2\n\n- F001, partly: the staircase of the east hall is one tone lighter than the hall, by tone points -20 (main) and 10 (highest). No line or floor changed. The difference is soft, and the tool gave no second step.\n\n# Round 1").replace("No notes and no findings this round.","No notes and no findings that round.")
    open('out/notes.md','w').write(n)
