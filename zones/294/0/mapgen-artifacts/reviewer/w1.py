import json
cov={
"L-5":"Walls and the tree by Lion Square as before; no dot or leader left beside the tree. Clean.",
"M-5":"The way to the closed Residential gate is open along its length, walls join. Clean.",
"L-6":"door.dynamis and its leader are gone; stairs, monument and tree are unchanged. Clean.",
"M-6":"No leader crosses wall-t942c3 any more; the name Lion Square stands clear of walls. Clean.",
"L-7":"Stairs, the block's outline and the balcony ledge as before. Clean.",
"M-7":"Walkway stairs, balcony ledge and the closed outer wall as before. Clean.",
"J-9":"Auction stairs, stall, tree and the lane's end as before. Clean.",
"K-9":"The dashed passages under the walkway and Cavalry Way as before. Clean.",
"L-9":"Eastgate's lawn, steps and outer wall as before. Clean.",
"I-10":"The closed block north of the stables' yard and the yard's floor as before. Clean.",
"J-10":"The side way to the stables' yard is open at both ends. Clean.",
"K-10":"door.dynamis-d and its leader are gone; the tree and the lawn stay. The one dot left is that of Southern San d'Oria, on open floor. Clean.",
"L-10":"The closed gate and the name Southern San d'Oria with its leader are unchanged. Clean.",
"I-11":"The stables' gold shape and outline without a name, as before. Clean.",
"J-11":"The words of door.dynamis-d are gone from the paper beside the yard; lawn, tree and wall unchanged. Clean."}
json.dump({"format":"remapster-review-delta/1",
"summary":"The two names of ways into Dynamis are gone with their leaders, and nothing else changed. The map matches its approved original but for what this zone lacks. No new findings.",
"remarks":{},"coverage":cov,"new":[],
"changes":[{"id":"F002","status":"fixed","why":"Both labels, their leaders and dots are gone from Eastgate (K-10) and Lion Square (L-6, M-6); the trees beside them and teleport.southern-sandoria are unchanged."}]},
open('out/review-delta.json','w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
def sub(a,b):
    global r
    assert a in r,a
    r=r.replace(a,b)
sub("# Review r0 of","# Review r1 of")
i=r.index("An alternate of 230/0."); j=r.index("## Routes")
r=r[:i]+"""An alternate of 230/0. r0 looked at the 15 spots, the whole map beside its original, and the walk, and raised F002: two names of ways into Dynamis that came over from the original. r1 looked at the 15 cells round that change. Both names are gone with their leaders, F002 is fixed, and there is no new finding. Only labels.json changed since r0.

"""+r[j:]
sub("The second dot in Eastgate, \"Dynamis - San d'Oria [D]\" at (1355, 1242), names a way that is not here: raised.","The second dot in Eastgate is gone (F002), so the only way out named there is the real one. Clear.")
sub("The dot \"Dynamis - San d'Oria\" at (1606, 716) reads as an exit, and there is none: raised.","The dot beside the tree at Lion Square is gone (F002), and nothing there reads as an exit. Clear.")
sub("- That no way leads from here to zone 185 or back into 294 rests","- F002: that no way leads from here to zone 185 or back into 294 rests")
sub("## Unsure\n\n","## Unsure\n\n- A later regeneration from 230/0 can bring the two names back (decorator's handoff `dynamis-names-gone`).\n")
open('out/report.md','w').write(r)
