import json
p='out/handoff.json'
d=json.load(open(p))
for e in d:
    if e['id']=='ponds':
        e['id']='hollows-are-pits'
        e['text']="Remark dry-hollows-no-water: the three hollows wall-1 (1232, 848), wall-2 (944, 1328) and wall-3 (1040, 1104) are dry pits, on purpose, though the brief's table of hollows with water lists them. The three pond shapes of the last run are out and nothing stands in their place. The cartographer's lines have the pit mark again, and the preview shows all three filled brown. This goes before F009 and the later sentence of W-12. The three small holes stay holes."
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
open(p,'a').write('\n')
