import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='hall-pillars':
        e['text']+=" W-08 has a newer line on such rocks (2026-12-30): a closed outline with bare paper inside, from about 10 px across. The outlines fit it, but the rm-f-rock fill that F001 asked for on 2026-12-27 is older than that line: decorator and reviewer, please settle which holds. The pillar at (1036,1030) is only 8 px across and stays, because it is a solid pillar like the others."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
s=s.replace("- from the last run,","- the six rocks in the hall: W-08 now asks for bare paper inside such rocks, while F001 gave them a rock fill. The outlines stay; the handoff hall-pillars asks the decorator and the reviewer to settle the fill;\n- from the last run,")
open(p,'w').write(s)
