import json
json.dump([{"id":"F009","reply":"fixed","text":"tree-9 stands 17 px farther down and 8 px farther right. Its crown begins at about y 1199, some 6 px under the sign's light edge (y 1193, as the finding gives it; my preview draws no signs). It stands behind tree-10 and touches no wall and no dashed way.","changed":["tree-9"]}],open('out/replies.json','w'),indent=2)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='signs-tree-9':
        e['applies_to']={"box":[1315,1160,1360,1246]}
        e['text']="tree-9 made way for the sign at (1334, 1172) (E-12, F009): 17 px down and 8 px right of its old place, so jungle-trees' \"places stay\" no longer holds for this one tree. Its trunk is hidden behind tree-10."
    if e['id']=='signs-second-arrow':
        e['text']="The hand-drawn arrow of second-yuhtunga-arrow at (540 to 600, 914) is taken out on purpose. Four ways lead to Yuhtunga Jungle, so each ends at a sign and has no arrow (E-12, Akaden and Spalose, 2026-12-30, later than the remark). The review of F002 confirms that each of these ways has its sign."
    if e['id']=='signs-expected':
        e['text']+=" The review of F002 found a sign at each of them."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
a,b=s.split("- The single tree at (1330, 1205)")
s=a+b.split("\n",1)[1]
s=s.replace("- jungle-trees: done in the last run, unchanged.","- jungle-trees: done in the last run. One single tree has moved since, see round r1.")
s+="""
## Round r1

- F009: tree-9 stands 17 px farther down and 8 px farther right, so that its crown is clear of the lower sign of the eastern temple. It now stands partly behind tree-10. The place of the sign's edge is from the finding, as my preview draws no signs.
- The reviewer found a sign at each way to Yuhtunga Jungle and the Temple of Uggalepih (F002), so the arrow taken out in r0 is not needed.
"""
open(p,'w').write(s)
