import json,os
r=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","out")
p=os.path.join(r,"review-delta.json"); d=json.load(open(p))
d["changes"][0]["why"]+=". Also in: J-8/c4 and d4, a pale patch with hard edges beside the cauldron, about (1316,1054) to (1328,1067)"
d["coverage"]["J-8"]+="; a pale tone patch beside the cauldron belongs to F009"
json.dump(d,open(p,"w"),indent=1)
q=os.path.join(r,"report.md"); t=open(q).read()
a=t.index("- drops: the tall ones")
t=t[:a]+"""- drops: I looked at those in the end hall, in the chambers of I-9 and J-8, and beside the pool in F-7: pillars, a bench, the cauldron and other furniture. Those round (893,905) are the drawn furnace. The ones at (1366,1118) and (1384,1118) in K-9 have the size and height of such pillars; I did not view them in 3D. The low ones, mostly under 2 yalms, I did not follow up one by one.
"""
t=t.replace("(small tone patches with hard edges, K-9 and F-7, for compose)","(small tone patches with hard edges, K-9, F-7 and J-8, for compose)")
open(q,"w").write(t)
