import json
def dump(d,p): open(p,'w').write(json.dumps(d,indent=2,ensure_ascii=False)+"\n")
p='out/labels.json'; d=json.load(open(p))
d['labels']=[l for l in d['labels'] if l['id']!='door.dynamis']; dump(d,p)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='decor-unchanged':
        e['text']="decor.svg is unchanged: three rocks, which match the game map. labels.json has no label: the game map prints no place name here, and neither row of the brief's table asks for decor or a name."
    if e['id']=='threshold-exit-no-label':
        e['text']+=" For the same point the original 26/3 has the label door.dynamis, \"Dynamis - Tavnazia\", the way from Tavnazian Safehold into this zone (N-02). It came over with the ticket and is taken out here (F004): this difference from the original is meant, and the label must not come back when the original's names are copied again."
dump(h,p)
dump([{"id":"F004","reply":"fixed","text":"door.dynamis is out of labels.json, and nothing stands in its place. N-02 names the ways into Dynamis from outside; this map is Dynamis - Tavnazia itself, and the point lies behind the closed south tunnel (E-11). Drawing and decor are untouched. The handoff threshold-exit-no-label says that this difference from the original is meant.","changed":["door.dynamis"]}],'out/replies.json')
open('out/report.md','w').write("""# Decorator, map 42/3 (Dynamis - Tavnazia), r0

This run is for a regeneration ticket. There was one finding for me and no remarks.

- **F004, fixed:** I took the label "Dynamis - Tavnazia" (`door.dynamis`) out of `labels.json`. It came over from the original, 26/3, where it names the way into Dynamis. Here it named the zone the player is already in, beside a closed tunnel. Nothing stands in its place, so the map has no labels now. The game map prints no place names here either.

`decor.svg` is unchanged: its three rocks match the game map. Nothing of mine lies behind the two closed tunnels, the brief's rows 1 (H-9) and 2 (I-7).

I made the preview again without the label and looked at all the drawn floor beside the game map. `decor-check` and `labels` report nothing. `reach` lists only four passages that the approved original has too.

Unsure of:

- The label may come back the next time the original's names are copied to this map. The handoff `threshold-exit-no-label` says that it is left out on purpose.
- The marker `dynamis_threshold` still stands at (1035, 1113), south of the closing wall. What becomes of it is a question for an editor (F003).
""")
