import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='one-way-drops':
        e['text']="The three one-way arrows (E-09) go from north to south over the ledges in F-6, F-7 and G-9 as the cartographer's handoff judged from the heights. The one in G-9 (one-way-3) stands at px x 928 by the remark g9-drop-arrow: a test in the game client found that the drop works at x 923 to 933 and that a low bank stops people at x 935 to 944. The two in F-6 and F-7 are not tested as far as I know. No source says that nobody can walk back up, at any of the three."
h.append({"id":"f010-left-as-is","for":["reviewer"],"text":"F010 is not carried out: the remark g9-drop-arrow says to change nothing else on the map, and it goes before a finding. The arrow of z27c and the shared name are as they were. If the editors allow it, see the suggestion in the reply to F010.","applies_to":{"box":[874,886,1144,1082]}})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F010","reply":"refused","text":"The finding is right about the distance: the tip is about 95 px below the name. But the editor's remark g9-drop-arrow says 'Change nothing else on the map', and a remark goes before a finding, so I left the arrow and the name alone. If the editors allow the change, a suggestion, not drawn or tried: keep the free arrow's start at 883,1080 and bring its tip up to about 883,1009, some 79 px below the name. That is tight, as the end of floor-10 and the arrow of z27e are less than 10 px away. Lowering the name instead would bring it onto the hills below it.","changed":[]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Decorator, map 79/2, r0

One remark, one finding. One shape changed.

- **g9-drop-arrow**, done: one-way-3 in G-9 stands 7 px farther west, its middle at px x 928. Height, size and direction are the same. The preview before and after differs only round this arrow.
- **F010**, refused: the remark says to change nothing else on the map, and it goes before a finding. The arrow of z27c still ends about 95 px below its name. A suggestion is in the reply, not tried.

## Unsure

- Whether "change nothing else" was meant to hold back F010 too. I took it as written.
- The drops in F-6 and F-7 are judged from the heights; I know of no test of them in the game.
- Whether people can walk back up at any of the three drops.
- The arrow of z27a still starts 18 px above the bend of floor-12 (F011, the cartographer's).
""")
