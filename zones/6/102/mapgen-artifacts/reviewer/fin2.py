import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is clear and complete: one tunnel from the exit to Uleguerand Range round two bends to the ice hall, which ends at the brown pit. The ticket's shelf north of the pit is now drawn as floor nobody reaches, with a pale rock side, and the upright wall end is gone. No finding is left."
d['remarks']={"cartographer:ticket-2026-12-31":"followed"}
d['new']=[]
d['changes']=[{"id":"F001","status":"fixed","why":"wall-1 ends at 845,727 and nothing crosses the start of the shelf. floor-1 runs on over it to the pit's edge, and wall-4 is pale (F-03) along the rock and the steep bank. The height map agrees: from 48.9 yalm at 846,732 a smooth slope down to 46.1 at 790,690, with steep rises only at wall-4. The pit's line, wall-3, rightly stays at full strength, as it also closes the hall (W-12). The floor runs about 13 px past 776,671 to the pit's corner, over the steep end of the shelf; that is small and leaves no gap."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r("One low finding at the hall's north corner (G-6).","The hall's north corner (G-6) is now open to the shelf; F001 is fixed.")
r("- The map names no other place","- From the hall on to the shelf north of the pit (G-6, F-6, F-5): open to the hall, ends at the pit's corner. Its pale rock side says that nobody gets there. The heights show one smooth slope, so no line belongs across it. Nothing raised.\n- The map names no other place")
r("- Whether the shelf north of the pit is worth drawing, as people are probably stopped before it.","- Whether people really cannot get onto the shelf north of the pit. An unseen wall in the data stops them before it; not tried in the game. Only its rock side is pale, as its other side is the line of the pit, so a player may take it for a short dead end of the hall.")
r("- decor.svg is empty","- The other drops the tool lists (960,816; 966,858; 954,812; 684,620; 1288,1458) are on rock or bare bank outside the walls.\n- decor.svg is empty")
open(p,'w').write(s)
