import json
T=['tower-north-gate-w','tower-north-gate-e','tower-west-gate-n','tower-west-gate-s','tower-victory-gate-n','tower-victory-gate-s']
json.dump([
{"id":"F010","reply":"fixed","text":"Both drawbridges have no fill now; the floor runs on through their thin outline.","changed":["drawbridge-north","drawbridge-west"]},
{"id":"F014","reply":"fixed","text":"The six gate towers are closed boxes with paper inside. Their inner ends lie on the notches of the wall; outward they reach as far as the game map draws them: to y 720 at the North Gate, x 720 at the West Gate, x 1473 at the Victory Gate. The ways between them stay open.","changed":T},
{"id":"F015","reply":"fixed","text":"Moved 34 px east and 22 px up, to x 1544 to 1582 and y 1000 to 1176: about 38 px clear of Galeserpent Square, and nearer to the way out.","changed":["place.victory-gate"]}],
open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
h.append({"id":"gate-towers-on-walls","for":["reviewer"],"text":"decor-check lists the six gate towers because their boxes lie on the notches of the street wall. That is on purpose (F014): each box draws its own outline along the wall it covers.","applies_to":{"box":[720,720,1473,998]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("round r0\n\nNo feedback and no open findings. F006 stays fixed: all 12 shops have names.","""rounds r0 and r1

## Round r1
- F010: the drawbridges have no fill any more, only their outline.
- F014: six gate towers added as closed boxes over the notches. `decor-check` lists them, as they lie on the wall on purpose.
- F015: Victory Gate moved 34 px east and 22 px up, away from Galeserpent Square.
- The new floorplan (straight ways out, fainter hall) touches nothing of the decor; the arrows still start past the ends of the ways.
- F006 stays fixed: all 12 shops have names. No feedback on this map.""")
open('out/report.md','w').write(r)
