import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='one-way-big-cave':
        e['applies_to']['box']=[1086,1010,1154,1035]
        e['text']+=" It has size 0.6 and passes between the rocks wall-7 and wall-9 (F004)."
json.dump(h,open(p,'w'),indent=2)
json.dump([{"id":"F004","reply":"fixed","text":"The arrow has size 0.6 now and crosses ledge-te43a8 at (1113, 1023). Its tip ends at about (1133, 1026), west of the two rocks wall-7 and wall-9 and level with the gap between them.","changed":["drop-big-cave"]}],open('out/replies.json','w'),indent=1)
p='out/report.md'; s=open(p).read()
s=s.replace("r0 of the regeneration\n\nOne remark, no findings.\n","r1 of the regeneration\n\nOne finding in this round, one remark from r0.\n\n- F004, fixed: the red arrow in the big cave has size 0.6 now and crosses the ledge farther south, at y 1023. Its tip ends west of the two rocks the cartographer has drawn since.")
s=s.replace("rocks the cartographer has drawn since.\n\n-","rocks the cartographer has drawn since.\n-")
s=s.replace("Unchanged from the last run: two flights of seven stair lines, the red arrows in the big cave and the east tunnel,","Unchanged from the last run: two flights of seven stair lines, the red arrow in the east tunnel,")
open(p,'w').write(s)
