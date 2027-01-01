import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="Every part of the stands now has its three stairs, and the edges of the ring and of the middle walk are open at each of them, but for the middle stair in the south-west, which an unseen wall shuts. The lines are clean. What is left is for compose: one floor colour for all heights, and no shadow."
d['new']=[]
d['changes']=[
{"id":"F001","status":"fixed","why":"All 24 lines of the middle walk end about 14 px off the piers, with the stairs open between. The 11 more gaps at the ring are right too: seen in 3D from 1040,1376 and 1130,632, the kerb above the top step is about as low as one step of the stair. The face I spoke of was the row beside it."},
{"id":"F002","status":"fixed","why":"All 24 flights are drawn, on both sides of all six piers and in both tiers, as thin and pale as the middle stairs. The seat rows end before them, and no line touches a pier."},
{"id":"F003","status":"open","why":"Still so: arena, middle walk, ring and north chamber are all #f1daa4 on the finished map, the tone has only the one shape over floor-1, and shading.gen.drops is empty. For the editors."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
def sub(a,b):
    global r
    assert a in r,a
    r=r.replace(a,b)
sub("# Review r0 of","# Review r1 of")
sub("- The stairs along the piers: missing on the map, and the middle walk's edges shut them. Raised for the cartographer and the decorator.","- Ring to the lowest seats by the stairs along the piers (walked again in r1): H-5 to H-6, F-6 to G-7, F-7 to G-7, F-9 to G-8, F-10 to G-9, H-11 to H-9, I-11 to I-9, K-10 to J-9, K-9 to J-8, K-7 to J-7, K-6 to J-7, I-5 to I-6. All open, at the ring too. F001 and F002 are fixed.\n- From Fei'Yin into the south-west seats: G-11, H-11, then the stair beside the south pier. The middle stair there stays shut by the unseen wall.")
sub("where the dashed walls begin. Fine.","where the dashed walls begin. The others are the ends of the ledges at the stairs along the piers. Fine.")
sub("- Where the stairs along the piers end at the top. The height map is cut at 20.6 yalm, and in 3D they seem to stop below a face at the ring.","- The kerb between the stairs along the piers and the ring: about one low step in 3D, looked at from close by at the north and south piers only. The height map is cut below it, so it is not measured.")
sub("- If they can, the south-west seats may be reached only by a drop from the ring in F-10, which would need a red arrow (E-09). I did not raise it, as nothing shows that people get there.\n","")
open('out/report.md','w').write(r)
