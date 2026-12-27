import json
p='out/handoff.json'; H=[h for h in json.load(open(p)) if not h['id'].startswith('gate-hut')]
H.insert(0,{"id":"gate-huts-open","for":["reviewer"],"applies_to":{"box":[900,1478,948,1514]},"text":"The two domed huts at the ways south, here and at (1190,1494), are landmark lines, open at their two doorways, with no fill: the way runs through. The game map draws them closed; the doorways are from the height map and the 3D view (F004)."})
json.dump(H,open(p,'w'),indent=2)
json.dump([
{"id":"F004","reply":"fixed","text":"The paper fill of both huts is gone and each outline is open at its two doorways, so the floor runs through. The rest of the outline is where it was. I checked the doorways against the height map and the walkable floor and drew them on the outline, about 10 to 12 px wide on the camp side and 8 px on the south side. svgq.py reach no longer reports a closed way there.","changed":["gate-hut-west","gate-hut-east","gate-hut-west-fill","gate-hut-east-fill"]},
{"id":"F005","reply":"fixed","text":"The north end of the edge moved 1 px west, to (688,1491), and now ends inside the wall line. In the preview nothing shows outside the wall.","changed":["pond-den-west-edge"]}],open('out/replies.json','w'),indent=2)
p='out/report.md'; s=open(p).read()
def r(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
r("r0\n\nNo remarks and no findings. The","r1\n\nNo remarks. Two findings this round:\n\n- **F004**, fixed: the two huts at the ways south are open at both doorways and have no fill; the floor runs through.\n- **F005**, fixed: the edge of the west pond ends inside the wall.\n\nThe")
r("What changed:","What changed in this run:")
r("the two huts at the ways south, the five closed tower huts and the block in the south camp have paper inside, so they do not read as floor.","the five closed tower huts and the block in the south camp have paper inside, so they do not read as floor. The two huts at the ways south are open outlines.")
r("- the two huts at the ways south: people walk through them, but closed and filled with paper, as L-01 asks, they may look as if they block the way;\n","- the two huts at the ways south: open, each is four short lines, which read less as a hut than the closed shape of the game map;\n")
open(p,'w').write(s)
