import json
s=open('scratch/build.py').read()
a="p=[(-6,0),(-6,14),(-18,14),(-18,33),(-9,33),(-9,42),(9,42),(9,33),(18,33),(18,14),(6,14),(6,0)]"
assert a in s
open('scratch/build.py','w').write(s.replace(a,"p=[(-6,0),(-6,6),(-18,18),(-18,30),(-6,42),(6,42),(18,30),(18,18),(6,6),(6,0)]"))
ids=["wall-1","wall-4","wall-5","wall-8","wall-17","wall-20","wall-21","wall-24"]
json.dump([{"id":"F003","reply":"fixed","text":"All 16 small rooms now have an outline with eight sides, 36 px across, about 11 yalms, with the opening 12 px wide as before. The eighth side is the opening. My folder does not show 178/1, so I fitted the shape to this map's floor; its proportions may differ a little from the outline at (948, 1104) there.","changed":ids}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='simplified-walls':
        b="The side chambers keep their true cross shape, where the game map has circles."
        assert b in e['text']
        e['text']=e['text'].replace(b,"The side chambers have eight sides, as on 178/1 (F003): the game map has circles, the data a cross with rounded corners.")
    if e['id']=='standing-stone-north':
        e['for']=['decorator','reviewer']; e['text']="A tall standing stone on a low rock stands on the floor here. It is left out on purpose, as on the other maps of the zone (F002)."
json.dump(h,open('out/handoff.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("# Cartographer, map 178/4, round r0\n\nNo findings or feedback were open.","# Cartographer, map 178/4, round r1\n\n## Findings\n\n- F003, fixed: the 16 side chambers have eight sides now, not a cross with twelve corners. The openings are as they were. Nothing else in the drawing changed.")
r=r.replace("## Unsure\n","## Unsure\n\n- Whether the side chambers match those of 178/1 exactly: I cannot see that map, so I took the proportions from the floor here.",1).replace("floor here.\n\n- The ribs","floor here.\n- The ribs")
open('out/report.md','w').write(r)
