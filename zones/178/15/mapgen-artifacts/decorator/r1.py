import json
json.dump([{"id":"F003","reply":"fixed","text":"The arrow now starts just past the open end of the low way, at about (1028, 874), and goes up between the end of the wall and the round room: angle -80, gap 22, length 44. Its head ends at about (1035, 831), under the label, and touches no line. The label stays where it was.","changed":["exit.zone_line:z4ye"]}],open("out/replies.json","w"),indent=1)
p="out/report.md"; s=open(p).read()
s=s.replace("r0\n\nThere were no remarks and no findings.\n","""r1

## This round
- **F003**, fixed: the arrow to The Celestial Nexus starts just past the open end of the low way and goes up between the wall's end and the north round room. The label did not move.
- **New floorplan** at the top of the spiral ramp (F001, the cartographer's): it touches nothing of mine, so the rest of the decor is as in r0. There were no remarks.
""")
open(p,"w").write(s)
