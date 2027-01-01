import json
b='out/'
d=json.load(open(b+'review-delta.json'))
d['summary']="All three findings are fixed and nothing new came up. The four areas have the right shape, their floor is open from end to end, and the windmills, towers, pillars, trees and rocks each read alone. Only the question to the editors about the hole in K-8 remains."
d['changes']=[
{"id":"F001","status":"fixed","why":"the whole windmill stands 10 px farther south, about 12 px of floor show between its upper arm and the rim, and it keeps clear of the hole and the rocks"},
{"id":"F002","status":"fixed","why":"the rim shows whole, only two thin branch tips of south-tree-1 touch it, and south-rock-1 is clear of south-tree-2"},
{"id":"F003","status":"fixed","why":"the outlines are gone on all four platforms; the light floor and the four pillars of each stay"}]
json.dump(d,open(b+'review-delta.json','w'),indent=1,ensure_ascii=False)
p=b+'report.md'; t=open(p).read()
def r(a,c):
    global t
    assert a in t,a; t=t.replace(a,c)
r('# Review r0 of','# Review r1 of')
r("nothing raised but the platform's outline.","nothing open; the platform's outline is gone (r1).")
r("raised a tree that hides the rim and a tree that runs into a rock (F-9).","the tree that hid the rim and the rock in F-9 are put right (r1).")
r("open in the data; raised the windmill in K-8, whose arm looks like a wall across the way to the north-west tip.","open; the windmill in K-8 now stands clear of the rim, and the way to the north-west tip reads as open (r1).")
open(p,'w').write(t)
