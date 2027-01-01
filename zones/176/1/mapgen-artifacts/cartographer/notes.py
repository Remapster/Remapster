import json
h=json.load(open('out/handoff.json',encoding='utf8')); d={e['id']:e for e in h}
e=d['plank-chamber']; a='with a ledge between the two (see plank-edge)'; assert a in e['text']
e['text']=e['text'].replace(a,'with no line between the two (see plank-edge)')
e=d['plank-edge']; e.pop('meant',None)
e['text']="Remark ticket-2026-12-31: the planks' east edge has no line any more, and that is meant (W-05). The planks lie about 0.8 yalm above the rock beside them, and the game map draws nothing here. Only the floor colour changes there. This takes back F005 and the older note that the edge is drawn as on map 176/3. A rope fence stands along the edge, and the data has an unseen wall along (407,749), (389,749), (389,766); no line is drawn for it. No red arrow belongs here."
e=d['plank-chamber-water']; e['applies_to']={'box':[388,764,420,782]}
e['text']="Remark ticket-2026-12-31 and F011: small pond at the south end of the low rock. The floor is cut out of it: decorator, fill it with rm-f-pond (S-03), right up to its edge: wall-48 by (397,779), (391,770), (396,767), (404,766), (412,767), (417,769), then the cave wall by (410,774) back to (397,779). The rock north of it stays floor. Question for the editor: does the water in the game end there? The data's water stops at about y 768, where the height map ends too, so the north shore is my estimate. If the whole low rock is under water, the pond grows up to the planks, on map 176/3 as well."
e=d['pond-h7']
e['text']+=" F012: the floor now follows the shore by (1032,938), (1038,947), (1043,959). Decorator: the edge of the fill pond.central has to go by the same three points, not by (1036,945) and (1036,947)."
json.dump(h,open('out/handoff.json','w',encoding='utf8'),indent=2,ensure_ascii=False)
json.dump([
{"id":"F011","reply":"partly","text":"The water is now a pond, but a small one at the south end, not the whole low ground. Remark ticket-2026-12-31 asks for the pool and names a small pool on map 176/3. The data has water only from about y 767 south, at -28.5 to -28.0, and the ground north of it is at about -27.8 without the mark. The same gravel on both sides is true, but does not show water. The north shore is a slight curve, no straight cut; its exact place is my estimate, and the question to the editor stays in the handoff. ledge-43 is gone, as the remark asks: the planks are about 0.8 yalm high and the game map draws no line (W-05). The decorator is told to fill the pond.","changed":["floor-1","floor-2","ledge-43","wall-48"]},
{"id":"F012","reply":"fixed","text":"floor-1 now follows wall-41 by (1032,938), (1038,947), (1043,959). The shore is unchanged. The handoff pond-h7 tells the decorator to take pond.central along the same points.","changed":["floor-1"]}
],open('out/replies.json','w',encoding='utf8'),indent=2)
open('out/report.md','a',encoding='utf8').write("""
# Third regeneration run of 2026-12-31, round r0

- **ticket-2026-12-31**, checked and done. The ledge along the planks (`ledge-43`) is gone: the planks are about 0.8 yalm above the rock, and the game map draws nothing there (W-05). This takes back F005.
- The pool at the south end of the low rock is cut out of the floor, with its edge as `wall-48` and the cave wall. The decorator fills it.
- **F011**, partly: the finding asked for a pond over the whole low rock. I drew only the part where the data has water; the rock north of it is a little higher and has no water mark.
- **F012**, fixed: the floor in H-7 follows the shore `wall-41`. The decorator has to move the edge of the fill too.
- **central-steps-ledges**, **east-steps-ledges** and **hollows-with-water**: drawn in earlier runs, unchanged but for the floor edge of F012.
- `svgq finish`: exits and doors are open. It still names the free end of `ledge-45`, which is meant, and 24 low drops without a line, up to 1.4 yalm, as many as before this run.

## Unsure
- Where the pool's north shore lies. The water data stops at about y 768, where the height map ends too. The question to the editor stays in the handoff.
- I cannot see the drawing of map 176/3 here. That it has a small pool and no ledge is taken from the remark, and the two pools may differ in shape.
- The data has an unseen wall along a short part of the planks' edge, and the low rock counts as out of reach. Without the ledge the map no longer shows that.
""")
