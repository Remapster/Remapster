import json
h=[x for x in json.load(open('out/handoff.json')) if x['id']!='pit-water-hidden']
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F006","reply":"fixed","text":"The label is 7 px higher (offset y 84). The grid line y 832 now runs through the gap between Lower, which ends at about 825, and Delkfutt's, which begins at about 840. The arrow and the tower's ring stay clear.","changed":["exit.zone_line:z3i4"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("decorator, round r0","decorator, rounds r0 and r1").replace("No feedback and no open findings this round. ","## Round r1\n- F006, fixed: Lower Delkfutt's Tower is 7 px higher, so the grid line runs through the gap between its first two lines.\n- The cartographer cut the pit out of the floor (F005): its water now shows, with no change to the decor.\n\nNo feedback. ")
r=r.replace("- The pit's water does not show: floor-1 covers it. This is in the handoff for the cartographer.\n","")
open('out/report.md','w').write(r)
