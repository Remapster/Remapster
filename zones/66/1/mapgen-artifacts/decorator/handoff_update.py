import json
p='out/handoff.json'
d=json.load(open(p))
for e in d:
    if e['id']=='trees-over-trunks':
        e['for']=['reviewer']
        e['text']=("A conifer (tree-1 to tree-7) stands for each of the seven big trunks. With its foot on the trunk, a tree covers the ledge north of it in most places, so each crown lies over its trunk instead and the foot stands 14 to 31 px south of it. That offset is on purpose. The trunk rings are out of the drawing (ticket-2026-12-31, F005): in the preview of this round all seven crowns are clean and the ground runs on under them. The trees are unchanged.")
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
