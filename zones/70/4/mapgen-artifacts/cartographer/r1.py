import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='counter-line':
        e.clear(); e.update({"id":"counter-line","for":["decorator","reviewer"],"text":"The reception counter has no wall line any more (F002). The floor runs on under it and behind it, and the walls round it are unchanged. The decorator draws the counter: its front runs (1014,1030), (1014,1018), (1018,1014), (1056,1014), (1060,1018), (1088,1018), and the band lies on the inner, south side. Until it is drawn, the hall looks open there; in the game people walk round the counter and cannot reach the staff side.","applies_to":{"box":[1012,1012,1090,1032]}})
json.dump(h,open('out/handoff.json','w'),indent=1,ensure_ascii=False)
json.dump([{"id":"F002","reply":"fixed","text":"wall-1 is out. The floor, wall-t0d06f and wall-t26522 are as they were. The handoff counter-line now gives the decorator the line of the counter's front.","changed":["wall-1"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("round r0\n\nNo remarks and no findings this round.\n","round r1\n\n## Round r1\n- F002, fixed: the counter's wall line (wall-1) is out, as a counter gets no wall line (W-05) and the other maps of this hall draw it as a counter. The decorator draws it. Nothing else in the drawing changed.\n")
r=r.replace("- The front of the reception counter, by hand after the surveyor's measures and the game map.\n","")
r=r.replace("the octagon platform have no lines.","the octagon platform have no lines. Nor has the counter, which is the decorator's.")
r=r.rstrip()+"\n- The sides of the way past the north door are solid. If a building lies over it outside, they should be dashed; the data here does not show it.\n"
open('out/report.md','w').write(r)
