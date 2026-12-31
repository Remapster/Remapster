import json
json.dump([{"id":"F013","reply":"fixed","text":"Added Aht Urhgan Whitegate, type door, on two lines north-west of the room, without arrow or leader. I took the north-west and not the north-east, as there it would stand under the open end of the covered way and read as that way's name.","changed":["door.aht-urhgan-whitegate"]}],open('out/replies.json','w'),indent=2)
r=open('out/report.md').read()
r=r.replace("# From the earlier run\n","## This run, round r1\n\n- F013, fixed: the teleport in the small room of K-6 has its name, Aht Urhgan Whitegate, small and pale, on two lines north-west of the room.\n- The floorplan did not change, and all else is as in round r0.\n\n# From the earlier run\n",1)
open('out/report.md','w').write(r)
