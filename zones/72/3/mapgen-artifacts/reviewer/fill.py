import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="Both changed remarks are followed: the red arrow into the low court is gone and the ledge is whole, and the three teleporter platforms are the stencil at the places and size asked for. Walls, doorways and stairs are clean and match the data and the game map. No findings."
d["remarks"]={"decorator:no-drop-court":"followed","decorator:platform-stencil":"followed"}
d["coverage"].update({
"H-8":"hall with the four column bases, all walls join; door _20q has its gap between wall-3 and wall-4, and _20w is a lid in the floor there; the small name Bhaflau Remnants stands beside the way it names, about 6 px clear of the walls",
"I-8":"east corridor closed at its shut door, as on the game map; the end of the small name lies on bare paper and crosses nothing",
"I-9":"bare paper; nothing missing"})
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review of 72/3 for the regeneration ticket, r0

Both changed remarks are followed (no-drop-court, platform-stencil). No findings. All 10 drawn cells were looked at.

## Routes

- North stairs to the hall, by H-7 and H-8: open at the door (1024, 960); the stairs end at a closed door. The small name says where the way leads.
- Hall to the south chamber, by H-8 and G-8: open through the door (928, 1056) and the doorway (896, 1021).
- South chamber round to the north and west chambers and back, by G-8, G-7, F-7 and F-8: every doorway is open.
- Hall to the east corridor, by H-8 and I-8: closed at its end. The door there is shut and the game map closes it too.
- Hall to the balcony and the low court, by H-9: the balcony is open to the hall. The ledge shuts off the court, which is right, as nobody can drop there (no-drop-court).

## Unsure, for the editors

- **The low court's lines.** The data gives no way to the court (H-9), but the game map gives it the floor colour. F-03 leaves that case to an editor. Its walls have full strength now; if it counts as a part nobody can reach, they should be paler. The marker map_to_a stands on it.
- **Bhaflau Remnants twice.** The large name is where the game map prints it, the small one marks the way (N-02). I took the way as a teleport, as the assault_seal marker stands there. If it counts as a door to another zone, E-04 would ask for an exit's label instead.
- **North stairs.** Whether players ever pass the door at (1024, 960) is not known. The floor behind it is walkable in the data.

## What the tools print, and why it is no finding

- Doors `_20b`, `_20q`: the openings are there; the wall ends lie just outside the tool's search. `_20w` lies in the floor at the same spot, `_20r` and `_20s` at C-5, far from this map's drawing.
- Drops with no line: the 12 listed are the 1 yalm edges of the two platforms in the hall, which the stencil shows. The other 15 have a drawn line just off.
- Reach: the two islands are explained by the handoffs no-exits and terrace-drop.
""")
