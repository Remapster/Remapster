import json
p='out/replies.json'; d=json.load(open(p))
d[0]["reply"]="partly"
d[0]["text"]=("The two side flights show on the map now: upright stair lines, west x 926 to 974 and east x 1076 to 1124, y 1563 to 1626. The landing stays plain and the outline is as it was. "
"The wide flight does NOT show. Its lines are in decor.svg (stair.cabin.1435 to stair.cabin.1555, x 974 to 1076), but compose leaves them out of the finished map. The likely reason is the rule that no stairs are drawn wholly inside a room (F-08): the flight lies wholly inside the outline of the wheelhouse (floor-6), one storey higher. I inferred that from the result; compose gives no message. "
"I did not put the lines on another drawing layer or join them to the side flights to get past that rule. Whether this flight may be an exception is for you or the editors to decide, and compose would have to let it through. "
"220/101 is not in my sandbox, so I matched its place and style from your text only.")
json.dump(d,open(p,'w'),indent=1)
p='out/handoff.json'; d=json.load(open(p))
for x in d:
    if x['id']=='stairwell-under-deck':
        x['text']="The stair lines at both ends of the dashed outline are the side flights down to the Lower Deck, one storey below the wheelhouse whose solid outline crosses them. The wide flight north of the landing is in decor.svg (stair.cabin.1435 to 1555), but compose leaves it out, probably as stairs wholly inside a room (F-08). It counts the wheelhouse above as that room, though the flight belongs to the cabin below. See the reply to F002."
json.dump(d,open(p,'w'),indent=1)
p='out/report.md'; r=open(p).read()
a=r.index('- **F002**'); b=r.index('## What I drew')
r=r[:a]+"""- **F002**: partly. The two side flights down to the Lower Deck show on the map, with a plain landing between them. The wide flight from the cabin to the landing is in `decor.svg`, but compose leaves it out, probably because it lies wholly inside the outline of the wheelhouse above it (F-08: no stairs wholly inside a room). To show it, the editors would have to allow the exception and compose would have to let it through.

"""+r[b:]
open(p,'w').write(r)
