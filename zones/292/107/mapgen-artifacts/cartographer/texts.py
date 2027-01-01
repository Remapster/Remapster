import json
f=json.load(open('findings.json'))['findings'][0]
json.dump([{"id":"F001","reply":"fixed","text":"data-unreached=\"1\" is on the sixteen outer outlines and on nothing else; no shape or point changed. In the preview they are pale, while the blocks, the line between block and slab, and the rim keep their full strength. The slabs keep their floor colour (F-03).","changed":f['ids']}],open('out/replies.json','w'),indent=2)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='plinth-parts':
        e['text']+=" The slab's three outer sides are pale on purpose (F-03, data-unreached); the block's outline, the line between the two included, keeps its full strength."
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
