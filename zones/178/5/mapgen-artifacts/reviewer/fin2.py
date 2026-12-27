import json
p='out/review-delta.json'; d=json.load(open(p))
print('new_remarks', json.load(open('round.json'))['new_remarks'])
d['coverage'].update({"J-7":"unchanged, corridor's outer wall joins the hall","I-8":"unchanged, basin and walls join","J-8":"unchanged, walls end on the basin's edge"})
d['summary']=("The map is as good as before and the warp platforms are plainer: the four lines across their ramps are gone and nothing else changed. "
 "One blemish is left, the platforms' place, about 3 px too far out.")
d['changes']=[
 {"id":"F001","status":"open","why":"ledge-1 and ledge-2 have not moved: the drops check still finds the 2 yalm drop at (978, 808) and (1070, 808) outside the line. The part about the decorator's ramp-top lines no longer applies, as those lines are gone."},
 {"id":"F002","status":"fixed","why":"All four lines are gone; each platform is the ledge alone, its ramp plain and open at the foot, in G-7 and I-7."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
i=r.index('## The checks')
r="""# Review r0 of map 178/5, after the zone review

The 13 cells asked for were looked at again. F002 is fixed: the four lines across the warp ramps are gone. F001 (low, cartographer) stays open: the platforms still stand about 3 px too far out. Nothing new.

"""+r[i:].replace("covered by the finding","covered by F001")
r=r.rstrip()+"\n- **Square ends at the ramps.** With the foot lines gone, the ramps' sides end square. I read them as the two sides of an opening, which keep their full width (W-10). If the editors see them as lines ending in the open, compose should taper them.\n"
open('out/report.md','w').write(r)
