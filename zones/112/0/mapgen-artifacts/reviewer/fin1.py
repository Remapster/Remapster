import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']['K-10']="unchanged: the pale east end of wall-36; clean"
d['summary']="The entrance to Dynamis - Xarcabard has its name now, clear of walls, grid lines and the Beaucedine label, and nothing else changed. Both rings of ticket-2026-12-31 are still pale. One low blemish is left for compose: past the Beaucedine exit the floor's edge does not follow the wall line."
d['new']=[]; d['remarks']={}
d['changes']=[
{"id":"F012","status":"fixed","why":"\"Dynamis - Xarcabard\" stands small and pale on one line north of the road, without an arrow; its leader crosses only wall-tf57b5. The dot at (1311, 1183) is 12 px from the marker but on the same piece of road and clear of both walls, which N-11 asks for, and the marker's place is not exact"},
{"id":"F013","status":"open","why":"compose has not changed it: bare paper still shows between floor-12 and the south wall at (1348, 1175) to (1354, 1185), and a corner of the floor outside the north wall near (1348, 1164)"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('scratch/r0-report.md').read()
a=r.index('## Routes'); 
r='''# Review r1, map 112/0 (Xarcabard), 2026-12-31

F012 is fixed: the entrance to Dynamis - Xarcabard has its name on the Beaucedine road. F013, the floor's edge just past the Beaucedine exit, is unchanged and stays open for compose (low). Nothing is new. The 9 cells round the change were looked at again; the other 30 were last looked at in r0. Both rings of ticket-2026-12-31 are still pale.

'''+r[a:]
def rep(x,y):
    global r
    assert x in r,x
    r=r.replace(x,y)
rep("Raised: the missing name of the Dynamis entrance at (1322, 1178), and the floor's edge near (1351, 1175).","Walked again in r1: the Dynamis entrance has its name, and its leader ends on the road. The floor's edge near (1351, 1175) is still off (F013).")
rep("mapgen places teleport names itself and placed none here, and the earlier reviews did not raise it. An editor may see it otherwise.","The decorator reads it the same way. mapgen places teleport names itself and placed none here, so an editor may see it otherwise. The dot is about 12 px west of the marker, whose place is not exact.")
rep("- lint: 35","- lint (r0): 35"); rep("- drops: 54","- drops (r0): 54"); rep("- stops: only","- stops (r0): only")
rep("- labels, leaders, decor-check, doors: nothing to raise.","- labels, leaders, decor-check (r1) and doors (r0): nothing to raise.")
rep("as no cell but J-9 raised a question","as no cell but J-9 and K-9 raised a question")
open('out/report.md','w').write(r)
