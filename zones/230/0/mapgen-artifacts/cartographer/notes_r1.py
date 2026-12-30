import json
p='out/handoff.json'; h=json.load(open(p))
for i,t,b in(('gate-wing-west','west',[1076,926,1140,962]),('gate-wing-east','east',[1164,926,1229,962])):
    h.append({"id":i,"for":["decorator","reviewer"],"text":"The %s wing of the gate to Northern San d'Oria is closed on purpose (F042): it is the stone base of the gate's tower, higher than a player's eye. The game map gives it the floor colour, so it keeps floor and a full outline. Nobody gets in, so svgq reach calls it an island. The way in the middle is open."%t,"applies_to":{"box":b},"meant":True})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
json.dump([{"id":"F042","reply":"fixed","text":"Added one built wall on each side of the middle way, at the corners you give: wall-46 from (1139,928) by (1139,935) and (1126,947) to the corner of ledge-1 at (1126,960), wall-47 mirrored to ledge-2 at (1178,960). The height map, the walkable floor and the 3D view to both sides confirm them. The wings keep their outline and floor, the way in the middle and the openings at y 990 to 1026 are unchanged, and the exit z6e4 is reachable.","changed":["wall-46","wall-47"]}],open('out/replies.json','w'),indent=2)
p='out/report.md'; s=open(p).read()
s=s.replace("cartographer, r0 of the regeneration run\n","cartographer, r1 of the regeneration run\n\n## Round r1\n\n- **F042**: fixed. The gate's walls beside the way to Northern San d'Oria are drawn (wall-46, wall-47), so its two wings are closed. Their outline and floor stay, as on the game map. Nothing else was changed in this round.\n\n## Round r0\n",1)
s=s.replace("The tavern is now an island, as the remark asks.","The tavern is now an island, as the remark asks, and so are the gate's two wings (F042).")
s=s.replace("There were no open findings. None","There were no open findings in r0. None")
s=s.replace("## Unsure\n\n","## Unsure\n\n- The gate's wings have full lines and the floor colour, as on the game map, though nobody gets in.\n",1)
open(p,'w').write(s)
