import json
p="out/handoff.json";h=json.load(open(p))
for e in h:
    if e["id"]=="gallery-stair":
        e["applies_to"]={"box":[1093,964,1136,1006]}
        e["text"]="The stairs from map 9/6 have two flights, both on floor-16 (floor-L0). The upper one comes down west from the gallery along the north wall: treads run north to south, x 1108 to 1133, y 966 to 980. The landing is the corner x 1095 to 1108, y 966 to 980: no treads. The lower one goes on down south along the west wall: treads run west to east, x 1095 to 1108, y 980 to 1003. Its foot at y 1003 is about 12 yalms down, by measure from the 3D views, on a platform of 9/6 that is not drawn here. Please draw the treads of both. The game map does not show this way."
h.append({"id":"stair-foot-open","for":["decorator","reviewer"],"applies_to":{"box":[1093,998,1110,1008]},"text":"wall-te849f (data-hole) is left open on purpose from (1095, 1003) to (1108, 1003), the foot of the lower flight (F005): a closed outline would put a wall across the way. compose warns that the fill leaves a gap there; in the preview it does not, the fill ends straight along the stairs' floor. As a way in context, compose cut the hole's outline and the west wall open, so the floor is not in context. lint names the parapet's end at (1108, 1003) for the same reason: it is where the parapet of the flight ends."})
json.dump(h,open(p,"w"),indent=1)
json.dump([{"id":"F005","reply":"fixed","text":"No line lies between the landing and the second flight any more. floor-16 turns south at the landing and shows the whole second flight, x 1095 to 1108, down to its foot at y 1003 (measured from two 3D views, to about 2 px). The parapet runs from (1133, 980) west to (1108, 980) and south to (1108, 1003). The foot is open too: the hole's outline has a gap of 13 px there, as a closed one would shut the way at its lower end. compose warns about the gap, but the preview shows the hole filled right up to the stairs' floor, with no gap in the fill. The west wall, the opening at the gallery (F002) and the rest of the hole are as they were. The treads of both flights are in the handoff gallery-stair, the open outline in stair-foot-open.","changed":["wall-te849f","floor-16","wall-t6fe44","floor-4"]}],open("out/replies.json","w"),indent=1)
p="out/report.md";s=open(p).read()
s=s.replace("- The strip of the gallery stairs needs its treads to read as a way down.\n","")
s+="""
# Round r1

- F005, fixed: the stairs' floor on the east gallery turns south at the landing and shows the second flight down to its foot at y 1003. No line crosses it at the head or at the foot.
- For that the outline of the east hole is open for 13 px at the foot. compose warns about it; the preview shows the fill whole. W-11 asks for a closed outline, so this is a departure on purpose. With a closed one the way would be shut at its foot.
- The curve of the east gallery's balcony is drawn in two parts, as compose gives an open outline corners there. Its shape is the same within 1 px.
- `lint` names the end of the flight's parapet at (1108, 1003): it ends there.

Unsure
- The foot at y 1003 is measured from the 3D views, not from the data of this map.
- Both flights need their treads to read as a way down.
"""
open(p,"w").write(s)
