import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The three notches are closed and the free rocks have their outlines with bare paper inside, in the right places. Walls join, and ways, exits and passages are open; pools, labels, arrows and geysers are right. Only the low finding for compose (F003) is left: the arrows' light border pales the lines beside them."
d['remarks']={"cartographer:rock-notches":"followed: at I-8 (1111,975), H-8 (982,1070) and J-10 (1297,1321) the wall runs straight across the mouth and the floor ends there; the ways keep their width"}
d['new']=[]
d['changes']=[{"id":"F003","status":"open","why":"Not changed: the border still pales ledge-4 and ledge-5 where the one-way arrows cross them (E-10/b3, F-12/d2), and ledge-1, ledge-2 and ledge-3 under the two-way arrows (J-3, H-9, I-8). It comes with the stencil, so this is for compose alone."}]
json.dump(d,open(p,'w'),indent=1);print(len(d['coverage']))
