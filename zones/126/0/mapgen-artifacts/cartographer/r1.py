import json
p='out/handoff.json'; H=json.load(open(p))
for h in H:
    if h['id']=='pit': h['text']="The ring at (1008, 944) is the edge of a pit about 15 yalm deep that nobody reaches. The floor has a hole there with the same points as ledge-t20ba0, so that the water in it shows, as on the game map (F005). The brief also lists the pit's bottom as floor nobody walks; the water goes first."
json.dump(H,open(p,'w'),indent=1,ensure_ascii=False)
json.dump([{"id":"F005","reply":"fixed","text":"floor-1 now has a hole along the ring of ledge-t20ba0, with the same points. The ring is unchanged, and water under it shows.","changed":["floor-1"]}],open('out/replies.json','w'),indent=1)
s=open('out/report.md').read()
s=s.replace("so there are no replies.","so there were no replies.")
s=s.replace("- The pit's bottom is floor, as the brief lists it. The game map shows it in the colour of the sea.\n","")
s+="\n## Round r1\n- F005, fixed: the floor has a hole at the pit (1008, 944), along its ring, so the water shows there. Nothing else in the drawing changed.\n"
open('out/report.md','w').write(s)
