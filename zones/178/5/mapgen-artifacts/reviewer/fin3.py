import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({"J-7":"unchanged, corridor's outer wall joins the hall","I-8":"unchanged, basin and walls join","J-8":"unchanged, walls end on the basin's edge"})
d['summary']=("The ways up to the two warp platforms now show as stairs, thin and faint, and nothing else changed. "
 "One blemish is left, the platforms' place, about 3 px too far out.")
d['changes']=[
 {"id":"F001","status":"open","why":"ledge-1 and ledge-2 have not moved: the 2 yalm drop at (978, 808) and (1070, 808) still lies outside the line. When they move, the eight stair lines can stay where they are, as they stand on the measured steps (x 936 to 950 in the west); the uppermost, now loose inside the ring, then meets its opening at about x 949 and 1099."},
 {"id":"F003","status":"fixed","why":"Four thin stair lines cross each flight, 4 px apart, and the foot is open. The 3D view shows treads there, and the heights climb in steps from 99.6 to 101.5 yalm between x 936 and 950."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
r="""# Review r0 of map 178/5, after the second zone review

The 13 cells asked for were looked at again. F003 is fixed: each way up to a warp platform has four stair lines and an open foot. F001 (low, cartographer) stays open: the platforms still stand about 3 px too far out. Nothing new.

My last two reviews called these ways up ramps and accepted them plain. That was wrong: the 3D view from close by and the measured heights show steps.

"""+r[r.index('## The checks'):]
r=r.replace("the sides of the two warp ramps","the sides of the two flights up to the warp platforms").replace("**Square ends at the ramps.** With the foot lines gone, the ramps' sides end square.","**Square ends at the stairs.** The sides of the two flights end square at the foot.")
open('out/report.md','w').write(r)
