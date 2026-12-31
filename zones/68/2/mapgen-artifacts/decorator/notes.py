import json
p='out/handoff.json';h=json.load(open(p))
for e in h:
    if e['id']=='arrows-along-tunnels':
        e['text']="The six one-way arrows at the ledges are turned along the tunnels, not square to their ledges, so that the tail lies on the high floor and the head on the low floor. They have 0.5 to 0.65 of the stencil's size, as the ways are narrow (L-06)."
h.append({"id":"way-down-arrows-small","for":["reviewer"],"text":"Remark way-down-arrows: the three red arrows at the ways down to 68/5 (D-8, E-9, F-9) are at size 0.3 and at the places the remark gives. They cross no ledge on purpose: the step lies a little further on, past the fade. Their tips lie where the way fades out.","applies_to":{"box":[530,1000,815,1200]}})
h.append({"id":"light-patch-is-rock","for":["reviewer"],"text":"The game map has a light patch between the tunnels here that looks like a chamber. The texture and the floor data have nothing there, so it is left as rock.","applies_to":{"box":[868,996,924,1056]}})
json.dump(h,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Decorator, map 68/2, round r0

## Remarks
- way-down-arrows: done. Three small red one-way arrows (size 0.3, about 15 px long) stand in the ways down to 68/5: D-8 at (544, 1043) pointing south, E-9 at (621, 1184) pointing west, F-9 at (787, 1184) pointing east. In the preview the red touches no wall. No ledge is drawn for them.

There were no findings. The rest of the decor and all labels are as they were. The new upper ledges on the two raised banks touch no arrow and no label.

## On the map
- The pool in the dead-end cave (E-8), in the pond colour. The game map gives it no name, so it has none.
- Nine red one-way arrows: six at the ledges the cartographer handed on, three at the ways down to 68/5.
- Three exit labels, "Wajaom Woodlands", each with its arrow.

## Left out
- Stairs: the passages to 68/5 slope evenly, with no steps in the texture.
- Other names: the game map prints none inside the caves.

## Unsure
- The three new arrows are much smaller than the other six (0.3 against 0.5 to 0.65) and are easy to miss when the whole map is seen at once. The remark asks for this size.
- The arrow at the round east chamber (K-8): its drop is only about 1.9 yalm, and nobody tried it in the game. If people can climb it, the ledge and the arrow both go.
- The game map has one name for both north exits; here each exit has its own.
""")
