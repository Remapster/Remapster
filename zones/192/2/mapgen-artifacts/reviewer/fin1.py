import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The dwelling's gallery now has its ledge, open at the steps and at the way in, and nothing else changed. The ways are open and the map follows the data and the game map. Only the subtitle is left, a question for the editors."
d["new"]=[]
d["changes"]=[
{"id":"F001","status":"fixed","why":"ledge-t9f112 and ledge-t5b761 follow the edge of the gallery in the height map, meet the outer rock wall on both sides of the way in, and leave the steps and the way in open. Leaving out the narrow arch over the way in is right."},
{"id":"F002","status":"open","why":"The subtitle still says Map #2 and Beetle's Burrow is nowhere on the map. It waits for the editors."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r1 of map 192/2

The seven cells asked for are looked at. Nothing medium or worse is open.

- **F001, dwelling in G-8: fixed.** The gallery has a ledge, open at the steps and at the way in.
- **F002, subtitle: open (low).** The game map says ~Beetle's Burrow~, the finished map says Map #2. The editors decide.

## Unsure

- The rock arch over the way into the dwelling is left out as too narrow. I could not tell whether people can walk across it.
- Doors _5c3, _5c4 and _5c7 are as wide as their corridor, though the doors are 2 to 3 yalm narrower: a jamb would show less than 1 px.
- The caves in the west lie about 8 yalm lower and have the same tone, from the smallest height range mapgen uses.

## Checks

reach is fine. The four loose ends lint names are the openings for the steps of two machines in the hall. The drops still listed are rims of rock walls, the sides of steps, and the dome with its low steps.
""")
