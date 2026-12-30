import json
h=[e for e in json.load(open('out/handoff.json')) if e['id']!='dragons-aery-short-arrow']
for e in h:
    if e['id']=='trees-moved':
        e['applies_to']['box']=[720,715,1380,1425]
        e['text']="giant-trees: six trees moved from where they stood, so that they hide less of the ways: tree-2 by 12 px (F014), tree-11 by 6, tree-12 by 20, tree-15 by 18, tree-16 by 13, tree-17 by 5. The other 14 feet have not moved."
    if e['id']=='one-way-small':
        e['id']='one-way-small'; e['applies_to']['box']=[1110,1205,1202,1242]
        e['text']="one-way-1 at the drop from Dragon's Aery (F011) is the stencil at 36 % of its own size, and one-way-2 at the mouth of that exit (F015) at 30 %, as the ways there are only about 10 to 20 px wide. The name Dragon's Aery has no brown arrow on purpose: people only arrive there."
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([
{"id":"F014","reply":"fixed","text":"tree-2 stands 12 px further east, its foot at (762, 821) on the land behind the wall, in the same size. Clear floor shows between its lowest western bough and the west wall, so the way south from Ro'Maeve reads as open.","changed":["tree-2"]},
{"id":"F015","reply":"fixed","text":"The brown arrow is off the label; the name stays where it was. one-way-2, at 0.3 of the stencil's size, points east at the mouth. It crosses at about (1129, 1233), 5 px west of the place you name, as the south wall bulges in at x 1139 and would touch the head. one-way-1 has not changed.","changed":["exit.zone_line:z3d6","one-way-2"]}],open('out/replies.json','w'),indent=2,ensure_ascii=False)
r=open('out/report.md').read()
r=r.replace("- The arrow to Dragon's Aery is short, for lack of room.\n","")
r+="""
# Round r1

- F014: tree-2 moved 12 px east. The way south from Ro'Maeve is open beside it. So six trees have moved in all, and 14 feet have not.
- F015: the name Dragon's Aery has no brown arrow any more, as people only arrive there. The red arrow one-way-2 at the mouth points east, into the zone.
- The changes to brief.md and tokens.css touch nothing of mine.

Unsure:

- one-way-2 is at the smallest size the style guide allows, so it is small at normal size.
"""
open('out/report.md','w').write(r)
