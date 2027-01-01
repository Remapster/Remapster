import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='lake-pillars':
        a='The light shapes in the two lakes are rock pillars'
        assert a in e['text']
        e['text']=e['text'].replace(a,'The closed outlines in the two lakes are rock pillars')
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F006","reply":"fixed","text":"data-pit is off wall-8 and wall-9, as the remark lava-lakes now asks. Both lakes show the ochre of the land, with no fill and no floor. Their lines, the rocks in them and the path between them are as they were. The small pools stay pits, as the remark says. The hall of 62/2 is that map's own change and I cannot see it from here.","changed":["wall-8","wall-9"]}],open('out/replies.json','w'),indent=2)
