import subprocess,json
R=[(1461,994),(1474,988),(1490,979),(1510,977),(1521,988),(1531,1004),(1548,1009),(1564,1000),(1564,981),(1550,970),(1531,968),(1518,956),(1515,940),(1520,924),(1513,906),(1501,890),(1486,869),(1468,859),(1453,851),(1451,836),(1462,817),(1465,797),(1455,784)]
P=R+[(2880-x,y) for x,y in reversed(R)]
d=f"M{P[0][0]},{P[0][1]}"
for i in range(len(P)-1):
    a,b,c,e=P[max(i-1,0)],P[i],P[i+1],P[min(i+2,len(P)-1)]
    d+=" C"+" ".join(f"{round(x)},{round(y)}" for x,y in((b[0]+(c[0]-a[0])/6,b[1]+(c[1]-a[1])/6),(c[0]-(e[0]-b[0])/6,c[1]-(e[1]-b[1])/6),c))
print(subprocess.run(["./mgpy","svgq.py","set","spire-platform","d="+d],capture_output=True,text=True))
p='out/labels.json';j=json.load(open(p));l=j['labels'][0]
l['arrow']={'angle':270.0,'gap':52,'length':36};l['label']['offset']=[142,-172]
json.dump(j,open(p,'w'),indent=1)
json.dump([
{"id":"spire-landmark","for":["reviewer"],"text":"The Spire of Holla and its platform are drawn as a landmark on paper colour, not as floor: nobody walks there on this map. The game map shows it as a dark blot, not gold. Shape and position are from the texture and height maps.","applies_to":{"box":[1308,776,1572,1012]}},
{"id":"exit-arrow-in-way","for":["reviewer"],"text":"The exit arrow is short and lies in the drawn way, not past its end: the Spire stands right there and would lie under the arrow. The label is moved to the right of the Spire for the same reason, without a leader.","applies_to":{"box":[1420,990,1830,1088]}},
{"id":"gate-end-structures","for":["reviewer"],"text":"The small round signs with four arms are the structures in the middle of the three gate ends. The game map does not show them; they are added because they explain these dead ends.","applies_to":{"box":[1048,1272,1064,1288]}}
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Decorator, map 16/0, r0

There were no remarks and no findings.

- Water: none. The game map and the data show none.
- Landmark: the Spire of Holla on its platform, the only one on the game map.
- Decorations: the small structure in each of the three gate ends. The game map does not show them.
- Labels: only the exit, Spire of Holla. The game map prints no name but the title, so the islands have none.
- Stairs: none on the walkable floor. The low step at the foot of the Spire is left out.

## Unsure

- The exit label stands right of the Spire, away from its arrow and without a leader. The arrow lies in the way, as the Spire fills the ground past its end.
- The three gate end signs can go if the map should show only what the game map shows.
- The spots of dead plants on the islands are left out, as the game map does not show them.
""")
