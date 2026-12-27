import json
json.dump([{"id":"F001","reply":"fixed","text":"ledge-19 now ends at (1112, 945), 9 px from wall-9, so compose no longer closes the gap. In the new preview the way from the head of the stairs west onto the south loft is open. ledge-20 is unchanged.","changed":["ledge-19"]}],open('out/replies.json','w'),indent=1)
p='out/handoff.json'; h=json.load(open(p))
e=next(x for x in h if x['id']=='store-cave-lofts')
e['text']+=" The edge between these stairs and the loft ends at (1112, 945) on purpose: people step from the head of the stairs west onto the loft there."
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
s=s.replace("# Periqia, map 56/7: round r0\n\nFirst drawing. There were no remarks and no findings to answer.\n","# Periqia, map 56/7\n\n## Round r1\n\n- **F001**, fixed: the edge beside the stairs of the south loft (`ledge-19`) ended 6 px from the wall, and compose closed that gap. It now ends 9 px away, and the way from the stairs onto the loft is open in the preview. Nothing else in the drawing changed.\n\nThe rest of this report is about the first drawing, round r0, and still holds. There were no remarks.\n")
open(p,'w').write(s)
